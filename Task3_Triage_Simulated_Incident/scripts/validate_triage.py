
import sys
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from triage_incidents import (
    INPUT_FILE,
    validate_input,
    perform_triage
)

BASE_DIR = SCRIPT_DIR.parent

TEMPLATE_FILE = (
    BASE_DIR / "input" / "validation-template.csv"
)

EVIDENCE_DIR = BASE_DIR / "evidence"

RESULT_FILE = EVIDENCE_DIR / "validation-results.csv"


# --------------------------------------------------
# 2. VALIDATION TESTS
# --------------------------------------------------

def run_tests():

    original_df = pd.read_csv(
        INPUT_FILE,
        dtype={"alert_id": str}
    )

    template = pd.read_csv(TEMPLATE_FILE)

    results = []

    # -----------------------------------------
    # TEST 1: NORMAL INPUT
    # -----------------------------------------

    try:

        validate_input(original_df)

        triage_df = perform_triage(original_df)

        if len(triage_df) != 24:
            raise AssertionError(
                "Expected 24 triage records."
            )

        results.append({
            "test_id": "T01",
            "expected": (
                "Accept 24 alerts and generate "
                "24 triage records"
            ),
            "observed": (
                f"Accepted {len(original_df)} alerts "
                f"and generated {len(triage_df)} triage records"
            ),
            "pass_fail": "PASS",
            "evidence": (
                "Input validation successful; "
                "triage output generated"
            )
        })

    except Exception as error:

        results.append({
            "test_id": "T01",
            "expected": (
                "Accept 24 alerts and generate "
                "24 triage records"
            ),
            "observed": str(error),
            "pass_fail": "FAIL",
            "evidence": "Normal input validation failed"
        })

    # -----------------------------------------
    # TEST 2: EMPTY INPUT
    # -----------------------------------------

    try:

        empty_df = original_df.iloc[0:0].copy()

        validate_input(empty_df)

        results.append({
            "test_id": "T02",
            "expected": "Reject empty input",
            "observed": "Empty input was accepted",
            "pass_fail": "FAIL",
            "evidence": "Empty input validation test"
        })

    except ValueError as error:

        results.append({
            "test_id": "T02",
            "expected": "Reject empty input",
            "observed": f"Rejected correctly: {error}",
            "pass_fail": "PASS",
            "evidence": "ValueError raised for empty input"
        })

    # -----------------------------------------
    # TEST 3: DUPLICATE ALERT ID
    # -----------------------------------------

    try:

        duplicate_df = pd.concat(
            [
                original_df,
                original_df.iloc[[0]]
            ],
            ignore_index=True
        )

        validate_input(duplicate_df)

        results.append({
            "test_id": "T03",
            "expected": "Reject duplicate alert IDs",
            "observed": "Duplicate alert ID was accepted",
            "pass_fail": "FAIL",
            "evidence": "Duplicate ID validation test"
        })

    except ValueError as error:

        results.append({
            "test_id": "T03",
            "expected": "Reject duplicate alert IDs",
            "observed": f"Rejected correctly: {error}",
            "pass_fail": "PASS",
            "evidence": "Duplicate alert ID detected"
        })

    # -----------------------------------------
    # 3. SAVE VALIDATION RESULTS
    # -----------------------------------------

    EVIDENCE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    result_df = pd.DataFrame(results)

    # Match results with the original template
    # using the unique test_id

    result_df = template[
        ["test_id", "test_case"]
    ].merge(
        result_df,
        on="test_id",
        how="left",
        validate="one_to_one"
    )

    # Check that every template test has a result
    if result_df["pass_fail"].isna().any():
        raise ValueError(
            "Some validation template tests have no results."
        )

    # Preserve the template's original test names
    result_df = result_df[
        [
            "test_id",
            "test_case",
            "expected",
            "observed",
            "pass_fail",
            "evidence"
        ]
    ]

    result_df.to_csv(
        RESULT_FILE,
        index=False
    )

    # -----------------------------------------
    # 4. DISPLAY VALIDATION SUMMARY
    # -----------------------------------------

    print("\nVALIDATION SUMMARY")
    print("=" * 45)

    for _, row in result_df.iterrows():

        print(
            f"{row['test_id']} | "
            f"{row['pass_fail']} | "
            f"{row['test_case']}"
        )

    total_tests = len(result_df)

    passed = (
        result_df["pass_fail"] == "PASS"
    ).sum()

    failed = (
        result_df["pass_fail"] == "FAIL"
    ).sum()

    print("\nTotal tests:", total_tests)
    print("Passed:", passed)
    print("Failed:", failed)

    print("\nEvidence saved to:")
    print(RESULT_FILE)

    if failed > 0:
        raise SystemExit(
            "Validation completed with failures."
        )

    print("\nAll validation tests passed!")


# --------------------------------------------------
# 5. PROGRAM ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    run_tests()
