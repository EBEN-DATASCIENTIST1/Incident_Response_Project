# Task 2 — Analyze Synthetic Alerts

## 1. Project Overview

This project is Task 2 of a four-task Cyber Security Incident Response Internship at **@SWYNEX TECHNOLOGY**.

The objective is to analyze synthetic security alerts from an authorized laboratory environment, identify alert patterns, and organize the results by asset and time.

The project uses Python and Pandas to automate alert processing, validation, and reporting.

## 2. Project Objectives

- Load and inspect synthetic security alert records.
- Validate the structure and integrity of the input dataset.
- Analyze alerts chronologically.
- Group alerts by asset and UTC hour.
- Summarize alerts by severity, event type, and source.
- Generate structured CSV reports.
- Validate the implementation using the supplied validation template.

## 3. Project Structure

```text
Task2_Analyze_Synthetic_Alerts/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── validation-template.csv
│
├── scripts/
│   ├── analyze_alerts.py
│   └── validate_alerts.py
│
├── output/
│   ├── alert_analysis.csv
│   ├── asset_summary.csv
│   ├── time_asset_summary.csv
│   ├── severity_summary.csv
│   ├── event_summary.csv
│   └── source_summary.csv
│
├── evidence/
│   ├── screenshots/
│   └── validation-results.csv
│
└── README.md
```

## 4. Tools and Technologies

- Python 3
- Pandas
- Visual Studio Code
- Windows PowerShell
- CSV files

## 5. Input Dataset

The supplied practice dataset contains 24 synthetic alert records and six fields:

| Field     | Description                 |
| --------- | --------------------------- |
| alert_id  | Unique alert identifier     |
| timestamp | Alert timestamp             |
| asset     | Associated laboratory asset |
| event     | Observed event type         |
| severity  | Alert severity              |
| source    | Alert source                |

The analysis preserves the original alert identifiers and source field values.

## 6. Methodology

### Step 1 — Data Loading and Validation

The program loads the CSV dataset and checks:

- Required columns are present.
- The dataset is not empty.
- Required fields do not contain missing or empty values.
- Alert IDs are unique.
- Timestamps can be parsed and converted to UTC.

### Step 2 — Chronological Analysis

Alerts are sorted by timestamp, asset, and alert ID.

### Step 3 — Asset-Based Analysis

Alerts are grouped by asset to identify:

- Total alert count.
- First and last observed timestamps.
- Observed event types.
- Observed severity levels.
- Observed sources.

### Step 4 — Time-Based Analysis

Alerts are grouped by asset and UTC calendar hour.

### Step 5 — Additional Summaries

Separate summaries are generated for severity, event type, and source.

## 7. Analysis Results

### Overall Findings

- Total alerts processed: 24
- Distinct assets: 3
- Distinct event types: 3
- Time grouping interval: One UTC calendar hour

### Alerts by Asset

| Asset     | Alert Count |
| --------- | ----------: |
| LAB-01    |           9 |
| LAB-02    |           7 |
| LAB-03    |           8 |
| **Total** |      **24** |

### Alerts by Severity

| Severity | Alert Count |
| -------- | ----------: |
| High     |           6 |
| Medium   |          10 |
| Low      |           8 |

### Alerts by Event Type

| Event         | Alert Count |
| ------------- | ----------: |
| health_check  |          10 |
| login_failed  |           7 |
| policy_denied |           7 |

### Alerts by Source

| Source       | Alert Count |
| ------------ | ----------: |
| lab-endpoint |           9 |
| lab-service  |           9 |
| lab-gateway  |           6 |

### Key Observations

- LAB-01 recorded the highest number of alerts.
- LAB-03 had the earliest first observed alert.
- LAB-02 had the latest last observed alert.
- The dataset contains 6 high-severity alerts.
- The alerts span 24 consecutive UTC hourly buckets.

These observations describe the supplied synthetic dataset. They do not establish that any asset was compromised.

## 8. Validation and Testing

Three validation cases were executed using the supplied validation template.

| Test ID | Test Case              | Expected Result                        | Result |
| ------- | ---------------------- | -------------------------------------- | ------ |
| T01     | Normal input           | Accept 24 alerts and identify 3 assets | PASS   |
| T02     | Missing or empty input | Reject an empty dataset                | PASS   |
| T03     | Constraint violation   | Reject duplicate alert IDs             | PASS   |

All three validation cases passed successfully.

Detailed validation results are saved in:

`evidence/validation-results.csv`

## 9. How to Execute the Project

Open PowerShell in the project directory.

### Install Pandas

```powershell
python -m pip install pandas
```

### Run the Alert Analysis

```powershell
python .\scripts\analyze_alerts.py
```

### Run the Validation Tests

```powershell
python .\scripts\validate_alerts.py
```

Generated CSV reports are saved in the `output/` directory.

## 10. Limitations

- The dataset contains synthetic laboratory records, not real production security logs.
- The analysis is based only on the supplied fields.
- The one-hour UTC grouping interval is an implementation choice.
- No IP addresses, user identities, network traffic, or endpoint forensic evidence were supplied.
- Alert severity is preserved from the input dataset and is not independently assessed.
- The results should not be interpreted as confirmation of a real security incident.

## 11. Conclusion

Task 2 successfully implemented an automated synthetic alert analysis workflow using Python and Pandas.

The solution processed 24 alerts, identified three assets, generated six structured CSV reports, and passed all three validation cases.

This task strengthened practical skills in security alert analysis, data validation, chronological investigation, Python automation, and technical documentation.

**Internship:** Cyber Security Incident Response  
**Organization:** @SWYNEX TECHNOLOGY  
**Task:** 2 of 4 — Analyze Synthetic Alerts
