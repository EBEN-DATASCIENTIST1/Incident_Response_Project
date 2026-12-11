# Task 1 — Inventory Authorized Lab

## 1. Project Context

This is Task 1 of a four-task simulated Cyber Security Incident Response Internship project.

The task involves creating an inventory of assets observed in a fictional defensive incident-response practice lab using the supplied synthetic data.

No real production systems or external infrastructure are accessed.

## 2. Objective

The objectives are to:

- Identify the assets represented in the supplied practice dataset.
- Generate an inventory containing observed asset information.
- Document the fictional lab scope and asset ownership status.
- Validate the inventory-generation process.
- Preserve execution logs and screenshots as supporting evidence.

## 3. Scope and Authorized Environment

- Environment: Fictional cybersecurity practice lab.
- Assets observed: LAB-01, LAB-02, LAB-03.
- Input dataset: `input/practice-data.csv` (24 records).
- Supporting reference: `input/data-dictionary.csv`.
- Supplied validation template: `input/validation-template.csv`.
- Only supplied synthetic practice data is processed.
- No real accounts, production systems, or external systems are accessed.

## 4. Asset Owners

The supplied files do not identify asset owners or custodians.

No owner names have been inferred or invented.

The inventory therefore records:

- Asset owner: Not specified in supplied files.
- Ownership status: Owner information required.

Ownership must be confirmed by an authorized lab representative before the inventory can be considered a complete asset register.

## 5. Input Data Fields

The six original fields are preserved:

| Field     | Description                |
| --------- | -------------------------- |
| alert_id  | Synthetic alert identifier |
| timestamp | ISO date/time              |
| asset     | Fictional asset identifier |
| event     | Fictional event type       |
| severity  | Fictional severity level   |
| source    | Event source               |

Alert identifiers are preserved as text.

Timestamps are interpreted as UTC because the supplied values use the `Z` suffix.

## 6. Tools and Technologies

- Python 3
- Pandas
- Visual Studio Code
- Windows PowerShell
- Microsoft Excel (for inspecting CSV outputs)

## 7. Implementation Methodology

The project uses two Python scripts.

### 7.1 Inventory Generation

Script: `scripts/build_inventory.py`

The script:

1. Reads the supplied practice dataset.
2. Checks required columns.
3. Rejects empty datasets and missing required values.
4. Checks for duplicate alert identifiers.
5. Validates timestamp values.
6. Groups records by asset.
7. Calculates the number of records associated with each asset.
8. Identifies the first and last observed timestamps.
9. Lists observed events, severities, and sources.
10. Records unavailable ownership information explicitly.

### 7.2 Generated Outputs

**File 1:** `output/inventory.csv`

Contains one inventory row for each distinct asset.

**File 2:** `output/asset-scope-and-owners.csv`

Documents the fictional lab scope and asset ownership status.

### 7.3 Inventory Summary

| Asset     | Records |
| --------- | ------: |
| LAB-01    |       9 |
| LAB-02    |       7 |
| LAB-03    |       8 |
| **Total** |  **24** |

## 8. Validation and Testing

Script: `scripts/validate_inventory.py`

Three validation cases were implemented and executed.

| Test ID | Test case              | Expected result                         | Actual result |
| ------- | ---------------------- | --------------------------------------- | ------------- |
| T01     | Normal input           | Accept 24 records and generate 3 assets | PASS          |
| T02     | Missing or empty input | Reject empty input                      | PASS          |
| T03     | Constraint violation   | Reject duplicate alert IDs              | PASS          |

**Validation summary:**

- Total tests: 3
- Passed: 3
- Failed: 0

Results are saved in:

`evidence/validation-results.csv`

The uniqueness of `alert_id` is treated as a data-integrity assumption for this exercise.

## 9. Reproduction Instructions

### Requirements

- Python 3
- Pandas

### Step 1: Install dependencies

```bash
python -m pip install pandas
```

### Step 2: Generate the inventory

```bash
python scripts/build_inventory.py
```

### Step 3: Execute validation tests

```bash
python scripts/validate_inventory.py
```

### Step 4: Verify generated files

Check the following directories:

- `output/`
- `evidence/`

The scripts use paths relative to the project directory.

## 10. Evidence and Documentation

The `evidence/` directory contains:

- `validation-results.csv`: Results of the three validation tests.
- `execution-log.txt`: PowerShell execution transcript.
- `screenshots/`: Six screenshots documenting project execution, outputs, validation, and evidence organization.

These materials provide supporting evidence of the implementation and testing process.

## 11. Assumptions

- Each distinct asset value represents one fictional lab asset.
- Timestamps are interpreted as UTC.
- Alert identifiers must be unique.
- Event, severity, and source values are reported as observed.
- Missing ownership information is not inferred.

## 12. Limitations

- The supplied dataset contains alert/event records, not a complete asset register.
- No asset owner, custodian, hostname, IP address, operating system, business function, physical location, or asset criticality is provided.
- Record counts and first/last-seen timestamps describe only the supplied 24 records.
- They do not establish the current operational state or complete activity history of any asset.
- No real incident, compromise, or malicious activity is established by the synthetic data.
- Asset ownership requires confirmation from an authorized lab representative.

## 13. Conclusion

Task 1 successfully generated an inventory for three fictional lab assets using the supplied 24 practice records.

The inventory-generation process was executed successfully, and all three validation cases passed.

The resulting inventory, ownership register, validation results, execution log, and screenshots are included as project deliverables.

This completes the implementation and validation work for Task 1 of the four-task Cyber Security Incident Response project.
