
import sys
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from build_playbook import (
    INPUT_FILE,
    OUTPUT_FILE,
    validate_input,
    generate_playbook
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

    # ----------------------------------------------
    # TEST 1: NORMAL INPUT
    # ----------------------------------------------

    try:

        validate_input(original_df)

        playbook = generate_playbook(original_df)

        # Verify required playbook sections

        required_sections = [
            "# INCIDENT RESPONSE PLAYBOOK",
            "Event-Specific Response Procedures",
            "Evidence Preservation",
            "Recovery Recommendations",
            "Assumptions and Limitations"
        ]

        missing_sections = [
            section for section in required_sections
            if section not in playbook
        ]

        if missing_sections:
            raise AssertionError(
                f"Missing playbook sections: {missing_sections}"
            )

        if len(original_df) != 24:
            raise AssertionError(
                "Expected 24 alerts."
            )

        if not OUTPUT_FILE.exists():
            raise AssertionError(
                "Response playbook output file not found."
            )

        if OUTPUT_FILE.stat().st_size == 0:
            raise AssertionError(
                "Response playbook is empty."
            )

        results.append({
            "test_id": "T01",
            "expected": (
                "Accept 24 alerts and generate "
                "a complete response playbook"
            ),
            "observed": (
                f"Accepted {len(original_df)} alerts; "
                "required sections verified; "
                "output file exists and is non-empty"
            ),
            "pass_fail": "PASS",
            "evidence": (
                "Input validation successful; "
                "playbook structure and output verified"
            )
        })

    except Exception as error:

        results.append({
            "test_id": "T01",
            "expected": (
                "Accept 24 alerts and generate "
                "a complete response playbook"
            ),
            "observed": str(error),
            "pass_fail": "FAIL",
            "evidence": "Normal input test failed"
        })

    # ----------------------------------------------
    # TEST 2: EMPTY INPUT
    # ----------------------------------------------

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

    # ----------------------------------------------
    # TEST 3: DUPLICATE ALERT ID
    # ----------------------------------------------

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

    # ----------------------------------------------
    # 3. SAVE VALIDATION RESULTS
    # ----------------------------------------------

    EVIDENCE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    result_df = pd.DataFrame(results)

    # Match using unique test IDs
    # Preserve the original template test names

    result_df = template[
        ["test_id", "test_case"]
    ].merge(
        result_df,
        on="test_id",
        how="left",
        validate="one_to_one"
    )

    if result_df["pass_fail"].isna().any():
        raise ValueError(
            "Some validation tests have no results."
        )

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

    # ----------------------------------------------
    # 4. DISPLAY RESULTS
    # ----------------------------------------------

    print("\nVALIDATION SUMMARY")
    print("=" * 45)

    for _, row in result_df.iterrows():

        print(
            f"{row['test_id']} | "
            f"{row['pass_fail']} | "
            f"{row['test_case']}"
        )

    total = len(result_df)

    passed = (
        result_df["pass_fail"] == "PASS"
    ).sum()

    failed = (
        result_df["pass_fail"] == "FAIL"
    ).sum()

    print("\nTotal tests:", total)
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
