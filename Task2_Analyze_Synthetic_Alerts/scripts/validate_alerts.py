
from pathlib import Path
import sys
import tempfile
import pandas as pd

from analyze_alerts import load_and_validate, analyze_alerts


PROJECT_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_DIR / "input" / "practice-data.csv"
TEMPLATE_FILE = PROJECT_DIR / "input" / "validation-template.csv"
EVIDENCE_DIR = PROJECT_DIR / "evidence"
RESULT_FILE = EVIDENCE_DIR / "validation-results.csv"


def run_validation():
    print("=" * 55)
    print("SYNTHETIC ALERT ANALYSIS - VALIDATION")
    print("=" * 55)

    results = []

    def record_result(test_id, test_case, expected, observed, passed, evidence):
        results.append({
            "test_id": test_id,
            "test_case": test_case,
            "expected": expected,
            "observed": observed,
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": evidence
        })

        print(f"\n{test_id}: {'PASS' if passed else 'FAIL'}")
        print(f"Expected: {expected}")
        print(f"Observed: {observed}")
        print(f"Evidence: {evidence}")

    # T01: Normal input
    try:
        data = load_and_validate(INPUT_FILE)
        analysis = analyze_alerts(data)
        asset_summary = analysis[1]

        passed = (
            len(data) == 24
            and asset_summary["asset"].nunique() == 3
        )

        observed = (
            f"Accepted {len(data)} alerts and generated "
            f"{len(asset_summary)} asset groups."
        )

        record_result(
            "T01",
            "Normal input",
            "Accept 24 valid alerts and identify 3 assets.",
            observed,
            passed,
            "Original practice-data.csv and generated analysis outputs."
        )

    except Exception as error:
        record_result(
            "T01",
            "Normal input",
            "Accept 24 valid alerts and identify 3 assets.",
            f"Unexpected rejection: {error}",
            False,
            "Normal input validation execution."
        )

    # Temporary directory for test inputs.
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_dir = Path(temp_dir)

        # T02: Empty input
        try:
            empty_file = temp_dir / "empty-input.csv"

            pd.DataFrame(columns=[
                "alert_id",
                "timestamp",
                "asset",
                "event",
                "severity",
                "source"
            ]).to_csv(empty_file, index=False)

            load_and_validate(empty_file)

            record_result(
                "T02",
                "Missing or empty input",
                "Reject an empty dataset.",
                "Empty dataset was incorrectly accepted.",
                False,
                "Temporary empty-input.csv"
            )

        except ValueError as error:
            record_result(
                "T02",
                "Missing or empty input",
                "Reject an empty dataset.",
                f"Rejected correctly: {error}",
                "no records" in str(error).lower(),
                "Temporary empty-input.csv"
            )

        except Exception as error:
            record_result(
                "T02",
                "Missing or empty input",
                "Reject an empty dataset.",
                f"Unexpected error: {error}",
                False,
                "Temporary empty-input.csv"
            )

        # T03: Duplicate alert ID
        try:
            duplicate_file = temp_dir / "duplicate-input.csv"

            duplicate_data = pd.read_csv(
                INPUT_FILE,
                dtype={"alert_id": str}
            )

            duplicate_data = pd.concat(
                [duplicate_data, duplicate_data.iloc[[0]]],
                ignore_index=True
            )

            duplicate_data.to_csv(duplicate_file, index=False)

            load_and_validate(duplicate_file)

            record_result(
                "T03",
                "Constraint violation",
                "Reject duplicate alert IDs.",
                "Duplicate alert ID was incorrectly accepted.",
                False,
                "Temporary duplicate-input.csv"
            )

        except ValueError as error:
            record_result(
                "T03",
                "Constraint violation",
                "Reject duplicate alert IDs.",
                f"Rejected correctly: {error}",
                "duplicate" in str(error).lower(),
                "Temporary duplicate-input.csv"
            )

        except Exception as error:
            record_result(
                "T03",
                "Constraint violation",
                "Reject duplicate alert IDs.",
                f"Unexpected error: {error}",
                False,
                "Temporary duplicate-input.csv"
            )

    # Save results using the supplied validation template.
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    template = pd.read_csv(TEMPLATE_FILE, dtype=str)

    results_df = pd.DataFrame(results)

    final_results = template[["test_id", "test_case"]].merge(
        results_df,
        on=["test_id", "test_case"],
        how="left"
    )

    final_results.to_csv(RESULT_FILE, index=False)

    print("\n" + "=" * 55)
    print("VALIDATION SUMMARY")
    print("=" * 55)

    print(final_results[
        ["test_id", "test_case", "pass_fail"]
    ].to_string(index=False))

    print(f"\nEvidence saved to: {RESULT_FILE}")

    if (final_results["pass_fail"] != "PASS").any():
        print("[FAILED] One or more validation cases failed.")
        sys.exit(1)

    print("\n[COMPLETED] All validation cases passed.")


if __name__ == "__main__":
    run_validation()
