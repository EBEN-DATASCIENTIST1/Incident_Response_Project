
from pathlib import Path
import pandas as pd

from build_inventory import build_inventory

# ==========================================
# PROJECT PATHS
# ==========================================

ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = ROOT / "input" / "practice-data.csv"

EVIDENCE_DIR = ROOT / "evidence"

RESULT_FILE = EVIDENCE_DIR / "validation-results.csv"


# ==========================================
# TEST RESULTS
# ==========================================

results = []


def record_result(
    test_id,
    test_case,
    expected,
    observed,
    passed
):

    results.append({

        "test_id": test_id,

        "test_case": test_case,

        "expected": expected,

        "observed": observed,

        "pass_fail": "PASS" if passed else "FAIL",

        "evidence": "Executed validation test"
    })


# ==========================================
# T01 - NORMAL INPUT
# ==========================================

def test_normal_input(data):

    print("\n[T01] Testing normal input...")

    try:

        inventory = build_inventory(data)

        passed = (
            len(data) == 24
            and len(inventory) == 3
        )

        observed = (
            f"Accepted {len(data)} records; "
            f"generated {len(inventory)} assets."
        )

        record_result(
            "T01",
            "Normal input",
            "Accept 24 records and generate 3 assets.",
            observed,
            passed
        )

    except ValueError as error:

        record_result(
            "T01",
            "Normal input",
            "Accept valid input.",
            str(error),
            False
        )


# ==========================================
# T02 - EMPTY INPUT
# ==========================================

def test_empty_input():

    print("\n[T02] Testing empty input...")

    empty_data = pd.DataFrame(
        columns=[
            "alert_id",
            "timestamp",
            "asset",
            "event",
            "severity",
            "source"
        ]
    )

    try:

        build_inventory(empty_data)

        observed = "Empty input was unexpectedly accepted."

        passed = False

    except ValueError as error:

        observed = f"Rejected correctly: {error}"

        passed = True

    record_result(
        "T02",
        "Missing or empty input",
        "Reject empty input.",
        observed,
        passed
    )


# ==========================================
# T03 - DUPLICATE ALERT ID
# ==========================================

def test_duplicate_id(data):

    print("\n[T03] Testing duplicate alert ID...")

    duplicate_data = data.copy()

    duplicate_data.loc[1, "alert_id"] = (
        duplicate_data.loc[0, "alert_id"]
    )

    try:

        build_inventory(duplicate_data)

        observed = "Duplicate alert ID was unexpectedly accepted."

        passed = False

    except ValueError as error:

        observed = f"Rejected correctly: {error}"

        passed = True

    record_result(
        "T03",
        "Constraint violation",
        "Reject duplicate alert IDs.",
        observed,
        passed
    )


# ==========================================
# MAIN VALIDATION PROGRAM
# ==========================================

def main():

    print("\n======================================")
    print("       INVENTORY VALIDATION")
    print("======================================")

    if not INPUT_FILE.exists():

        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    data = pd.read_csv(
        INPUT_FILE,
        dtype={
            "alert_id": "string",
            "asset": "string"
        }
    )

    print(f"\nLoaded {len(data)} input records.")

    test_normal_input(data)

    test_empty_input()

    test_duplicate_id(data)

    # Save validation evidence

    EVIDENCE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        RESULT_FILE,
        index=False,
        encoding="utf-8"
    )

    # Display results

    print("\n======================================")
    print("          VALIDATION RESULTS")
    print("======================================")

    for result in results:

        print(
            f"\nTest ID : {result['test_id']}"
        )

        print(
            f"Test    : {result['test_case']}"
        )

        print(
            f"Result  : {result['pass_fail']}"
        )

        print(
            f"Details : {result['observed']}"
        )

    passed = sum(
        r["pass_fail"] == "PASS"
        for r in results
    )

    failed = len(results) - passed

    
    print("           TEST SUMMARY")
    

    print(f"Total tests : {len(results)}")
    print(f"Passed      : {passed}")
    print(f"Failed      : {failed}")

    print(f"\nEvidence saved to: {RESULT_FILE}")

    if failed == 0:

        print("\n[SUCCESS] All validation tests passed.")

    else:

        print("\n[WARNING] Some validation tests failed.")

   
    if failed > 0:
        raise SystemExit(1)


if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        print("\n[ERROR] Validation execution failed.")
        print(f"Reason: {error}")
        raise SystemExit(1)
