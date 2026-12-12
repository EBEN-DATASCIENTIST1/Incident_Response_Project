
from pathlib import Path
import pandas as pd

# ==========================================
# PROJECT PATHS
# ==========================================

ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = ROOT / "input" / "practice-data.csv"
OUTPUT_DIR = ROOT / "output"

INVENTORY_FILE = OUTPUT_DIR / "inventory.csv"
SCOPE_FILE = OUTPUT_DIR / "asset-scope-and-owners.csv"

REQUIRED_COLUMNS = [
    "alert_id",
    "timestamp",
    "asset",
    "event",
    "severity",
    "source"
]


# ==========================================
# INVENTORY VALIDATION
# ==========================================

def build_inventory(df):

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df.empty:
        raise ValueError("Input file contains no records.")

    if df[REQUIRED_COLUMNS].isna().any().any():
        raise ValueError(
            "Input contains missing values in required fields."
        )

    if df["alert_id"].duplicated().any():
        raise ValueError(
            "Duplicate alert IDs detected."
        )

    timestamps = pd.to_datetime(
        df["timestamp"],
        utc=True,
        errors="coerce"
    )

    if timestamps.isna().any():
        raise ValueError(
            "Invalid timestamp detected in input data."
        )

    work = df.copy()
    work["_timestamp_utc"] = timestamps

    inventory_rows = []

    for asset, group in work.groupby("asset", sort=True):

        inventory_rows.append({

            "asset": asset,

            "record_count": len(group),

            "first_seen_utc":
                group["_timestamp_utc"].min().strftime(
                    "%Y-%m-%dT%H:%M:%SZ"
                ),

            "last_seen_utc":
                group["_timestamp_utc"].max().strftime(
                    "%Y-%m-%dT%H:%M:%SZ"
                ),

            "observed_events":
                "; ".join(sorted(group["event"].unique())),

            "observed_severities":
                "; ".join(sorted(group["severity"].unique())),

            "observed_sources":
                "; ".join(sorted(group["source"].unique())),

            "asset_owner":
                "Not specified in supplied files",

            "asset_description":
                "Fictional lab asset; description not supplied",

            "ownership_status":
                "Owner information required"
        })

    return pd.DataFrame(inventory_rows)


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    print("\n======================================")
    print("       AUTHORIZED LAB INVENTORY")
    print("======================================")

    print("\n[INFO] Reading input dataset...")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    df = pd.read_csv(
        INPUT_FILE,
        dtype={
            "alert_id": "string",
            "asset": "string"
        }
    )

    print(f"[SUCCESS] Loaded {len(df)} records.")

    print("\n[INFO] Validating input data...")

    inventory = build_inventory(df)

    print("[SUCCESS] Input validation completed.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("\n[INFO] Generating asset inventory...")

    inventory.to_csv(
        INVENTORY_FILE,
        index=False,
        encoding="utf-8"
    )

    # Generate scope and ownership register
    scope = pd.DataFrame([
        {
            "asset": asset,
            "scope": "Included - fictional practice lab",
            "asset_owner": "Not specified in supplied files",
            "owner_status": "Confirmation required",
            "basis": "Observed in practice-data.csv"
        }
        for asset in sorted(df["asset"].unique())
    ])

    scope.to_csv(
        SCOPE_FILE,
        index=False,
        encoding="utf-8"
    )

    print("[SUCCESS] Inventory generated.")
    print("[SUCCESS] Asset scope and ownership register generated.")

    print("\n======================================")
    print("          EXECUTION SUMMARY")
    print("======================================")

    print(f"Total records processed : {len(df)}")
    print(f"Distinct assets found   : {len(inventory)}")

    for _, row in inventory.iterrows():
        print(
            f"Asset: {row['asset']} | "
            f"Records: {row['record_count']}"
        )

    print("\nGenerated files:")

    print(f"1. {INVENTORY_FILE}")
    print(f"2. {SCOPE_FILE}")

    print("\n[COMPLETED] Inventory generation successful.")
    print("======================================\n")


if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        print("\n[ERROR] Inventory generation failed.")
        print(f"Reason: {error}")
        raise SystemExit(1)
