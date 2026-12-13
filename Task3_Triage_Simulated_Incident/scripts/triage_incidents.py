
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "triage_notes.csv"

REQUIRED_COLUMNS = [
    "alert_id",
    "timestamp",
    "asset",
    "event",
    "severity",
    "source"
]

VALID_SEVERITIES = ["high", "medium", "low"]

# --------------------------------------------------
# 2. EVENT INVESTIGATION GUIDANCE
# --------------------------------------------------

EVENT_GUIDANCE = {
    "login_failed": {
        "action": "Review authentication logs, identify repeated failures, and check for suspicious access patterns.",
        "uncertainty": "Failed authentication does not establish successful unauthorized access."
    },

    "policy_denied": {
        "action": "Review the applicable security policy and determine why the action was denied.",
        "uncertainty": "A denied action does not establish malicious activity."
    },

    "health_check": {
        "action": "Verify system health, service availability, and related monitoring records.",
        "uncertainty": "A health check alert alone does not establish a security incident."
    }
}

# --------------------------------------------------
# 3. ASSIGN INVESTIGATION PRIORITY
# --------------------------------------------------

def assign_priority(severity):

    severity = severity.lower()

    priorities = {
        "high": "P1",
        "medium": "P2",
        "low": "P3"
    }

    return priorities[severity]


def create_rationale(row):

    severity = row["severity"].lower()
    event = row["event"]

    priority = assign_priority(severity)

    return (
        f"{severity.upper()} severity alert involving "
        f"{event} on {row['asset']}. "
        f"Assigned {priority} based on the supplied severity."
    )


# --------------------------------------------------
# 4. VALIDATE INPUT DATA
# --------------------------------------------------

def validate_input(df):

    if df.empty:
        raise ValueError("Input file contains no records.")

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Input contains missing required values.")

    if df["alert_id"].duplicated().any():
        duplicates = df.loc[
            df["alert_id"].duplicated(),
            "alert_id"
        ].tolist()

        raise ValueError(
            f"Duplicate alert_id value(s): {duplicates}"
        )

    invalid_severity = ~df["severity"].str.lower().isin(
        VALID_SEVERITIES
    )

    if invalid_severity.any():
        raise ValueError("Input contains invalid severity values.")

    if not df["timestamp"].apply(
        lambda x: pd.notna(pd.to_datetime(x, utc=True, errors="coerce"))
    ).all():
        raise ValueError("Input contains invalid timestamps.")

    if not df["event"].isin(EVENT_GUIDANCE).all():
        raise ValueError("Input contains unsupported event types.")

    print("Input validation: PASS")


# --------------------------------------------------
# 5. PERFORM INCIDENT TRIAGE
# --------------------------------------------------

def perform_triage(df):

    results = []

    for _, row in df.iterrows():

        event = row["event"]
        severity = row["severity"].lower()

        priority = assign_priority(severity)

        guidance = EVENT_GUIDANCE[event]

        result = {
            "alert_id": row["alert_id"],
            "timestamp": row["timestamp"],
            "asset": row["asset"],
            "event": event,
            "severity": severity,
            "source": row["source"],
            "priority": priority,
            "triage_rationale": create_rationale(row),
            "recommended_action": guidance["action"],
            "uncertainty": guidance["uncertainty"]
        }

        results.append(result)

    result_df = pd.DataFrame(results)

    # Sort by priority and then timestamp
    priority_order = {
        "P1": 1,
        "P2": 2,
        "P3": 3
    }

    result_df["priority_order"] = result_df["priority"].map(
        priority_order
    )

    result_df = result_df.sort_values(
        by=["priority_order", "timestamp"]
    )

    result_df = result_df.drop(
        columns=["priority_order"]
    )

    return result_df


# --------------------------------------------------
# 6. MAIN EXECUTION
# --------------------------------------------------

def main():

    try:

        print("=" * 55)
        print("SIMULATED INCIDENT TRIAGE")
        print("=" * 55)

        if not INPUT_FILE.exists():
            raise FileNotFoundError(
                f"Input file not found: {INPUT_FILE}"
            )

        df = pd.read_csv(
            INPUT_FILE,
            dtype={"alert_id": str}
        )

        print(f"Loaded alerts: {len(df)}")

        validate_input(df)

        triage_results = perform_triage(df)

        OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        triage_results.to_csv(
            OUTPUT_FILE,
            index=False
        )

        print("\nTRIAGE SUMMARY")
        print("-" * 30)

        print(
            triage_results["priority"]
            .value_counts()
            .sort_index()
            .to_string()
        )

        print("\nTotal alerts processed:", len(triage_results))

        print("\nOutput successfully created:")
        print(OUTPUT_FILE)

        print("\nIncident triage completed.")

    except Exception as error:

        print("\nERROR:", error)
        raise


if __name__ == "__main__":
    main()
