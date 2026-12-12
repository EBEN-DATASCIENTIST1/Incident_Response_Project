
from pathlib import Path
import sys
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_DIR / "input" / "practice-data.csv"
OUTPUT_DIR = PROJECT_DIR / "output"

REQUIRED_COLUMNS = [
    "alert_id",
    "timestamp",
    "asset",
    "event",
    "severity",
    "source"
]

def load_and_validate(file_path):
    """Load the alert dataset and validate its structure and contents."""

    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    data = pd.read_csv(file_path, dtype={"alert_id": str})

    if data.empty:
        raise ValueError("Input contains no records.")

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Reject missing or empty required values.
    for column in REQUIRED_COLUMNS:
        if data[column].isna().any():
            raise ValueError(
                f"Missing values detected in column: {column}"
            )

        if data[column].astype(str).str.strip().eq("").any():
            raise ValueError(
                f"Empty values detected in column: {column}"
            )

    # Alert identifiers must be unique.
    if data["alert_id"].duplicated().any():
        duplicates = data.loc[
            data["alert_id"].duplicated(),
            "alert_id"
        ].tolist()

        raise ValueError(
            f"Duplicate alert_id value(s): {duplicates}"
        )

    # Convert timestamps to UTC and reject invalid values.
    data["timestamp"] = pd.to_datetime(
        data["timestamp"],
        utc=True,
        errors="coerce"
    )

    if data["timestamp"].isna().any():
        raise ValueError("Invalid timestamp value(s) detected.")

    return data

def analyze_alerts(data):
    """Generate chronological, asset-based and time-based analysis."""

    data = data.copy()

    # Grouping interval: one UTC calendar hour.
    data["time_bucket_utc"] = (
        data["timestamp"].dt.floor("h")
    )

    # Chronological alert output.
    chronological = data.sort_values(
        ["timestamp", "asset", "alert_id"]
    )

    # Summary by asset.
    asset_summary = (
        data.groupby("asset")
        .agg(
            alert_count=("alert_id", "count"),
            first_seen_utc=("timestamp", "min"),
            last_seen_utc=("timestamp", "max"),
            event_types=("event", lambda x: ", ".join(sorted(x.unique()))),
            severity_levels=("severity", lambda x: ", ".join(sorted(x.unique()))),
            sources=("source", lambda x: ", ".join(sorted(x.unique())))
        )
        .reset_index()
    )

    # Summary grouped by asset and UTC hour.
    time_asset_summary = (
        data.groupby(["time_bucket_utc", "asset"])
        .agg(
            alert_count=("alert_id", "count"),
            alert_ids=("alert_id", lambda x: ", ".join(x)),
            event_types=("event", lambda x: ", ".join(sorted(x.unique()))),
            severity_levels=("severity", lambda x: ", ".join(sorted(x.unique())))
        )
        .reset_index()
        .sort_values(["time_bucket_utc", "asset"])
    )

    # Summary by severity.
    severity_summary = (
        data.groupby("severity")
        .size()
        .reset_index(name="alert_count")
        .sort_values("severity")
    )

    # Summary by event type.
    event_summary = (
        data.groupby("event")
        .size()
        .reset_index(name="alert_count")
        .sort_values("event")
    )

    # Summary by source.
    source_summary = (
        data.groupby("source")
        .size()
        .reset_index(name="alert_count")
        .sort_values("source")
    )

    return (
        chronological,
        asset_summary,
        time_asset_summary,
        severity_summary,
        event_summary,
        source_summary
    )

def main():
    print("=" * 55)
    print("SYNTHETIC ALERT ANALYSIS")
    print("=" * 55)

    try:
        print("[INFO] Reading input dataset...")
        data = load_and_validate(INPUT_FILE)

        print(f"[SUCCESS] Loaded {len(data)} alerts.")
        print("[SUCCESS] Input validation completed.")

        results = analyze_alerts(data)

        (
            chronological,
            asset_summary,
            time_asset_summary,
            severity_summary,
            event_summary,
            source_summary
        ) = results

        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        outputs = {
            "alert_analysis.csv": chronological,
            "asset_summary.csv": asset_summary,
            "time_asset_summary.csv": time_asset_summary,
            "severity_summary.csv": severity_summary,
            "event_summary.csv": event_summary,
            "source_summary.csv": source_summary
        }

        for filename, dataframe in outputs.items():
            output_path = OUTPUT_DIR / filename
            dataframe.to_csv(output_path, index=False)
            print(f"[SUCCESS] Created: {filename}")

        print("\n" + "=" * 55)
        print("ANALYSIS SUMMARY")
        print("=" * 55)

        print(f"Total alerts: {len(data)}")
        print(f"Distinct assets: {data['asset'].nunique()}")
        print(f"Distinct event types: {data['event'].nunique()}")

        print("\nAlerts by asset:")
        print(asset_summary[["asset", "alert_count"]].to_string(index=False))

        print("\nAlerts by severity:")
        print(severity_summary.to_string(index=False))

        print("\nAlerts by event:")
        print(event_summary.to_string(index=False))

        print("\n[COMPLETED] Alert analysis generated successfully.")

    except Exception as error:
        print(f"[ERROR] {error}")
        sys.exit(1)

if __name__ == "__main__":
    main()