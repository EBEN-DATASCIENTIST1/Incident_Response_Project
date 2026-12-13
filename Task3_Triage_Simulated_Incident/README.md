# Task 3 – Triage Simulated Incident

## 1. Project Overview

This project focuses on cybersecurity incident triage using synthetic security alert data.

The objective is to examine simulated security alerts, assign investigation priorities, recommend appropriate investigation actions, and document the results.

The project uses Python and Pandas to automate the triage process.

**Environment:** Authorized fictional cybersecurity practice lab.

## 2. Project Objectives

- Load and validate simulated security alerts.
- Identify different event types and severity levels.
- Assign investigation priorities.
- Generate triage rationales.
- Recommend investigation actions.
- Document uncertainties and limitations.
- Validate the program using different test cases.

## 3. Dataset Description

The project uses three supplied CSV files:

| File                    | Description                            |
| ----------------------- | -------------------------------------- |
| practice-data.csv       | Contains 24 simulated security alerts. |
| data-dictionary.csv     | Explains the input fields.             |
| validation-template.csv | Provides the validation test cases.    |

The dataset contains three fictional assets:

- LAB-01
- LAB-02
- LAB-03

The six input fields are:

- alert_id
- timestamp
- asset
- event
- severity
- source

## 4. Tools and Technologies

- Python
- Pandas
- PowerShell
- Visual Studio Code
- Git and GitHub

## 5. Triage Methodology

The project assigns investigation priorities according to the supplied alert severity.

| Severity | Priority | Description                     |
| -------- | -------- | ------------------------------- |
| High     | P1       | Highest investigation priority  |
| Medium   | P2       | Moderate investigation priority |
| Low      | P3       | Lower investigation priority    |

The program also considers event types when generating investigation recommendations.

### Event Types

**login_failed:** Review authentication logs and identify suspicious login patterns.

**policy_denied:** Examine the applicable security policy and investigate the denied activity.

**health_check:** Verify system health and service availability.

The assigned priority is based on the supplied severity. It does not independently establish the likelihood or impact of a security incident.

## 6. Project Structure

```text
Task3_Triage_Simulated_Incident/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── validation-template.csv
│
├── output/
│   └── triage_notes.csv
│
├── scripts/
│   ├── triage_incidents.py
│   └── validate_triage.py
│
├── evidence/
│   ├── screenshots/
│   └── validation-results.csv
│
└── README.md
```

## 7. Execution Instructions

### Step 1: Install the dependency

```bash
pip install pandas
```

### Step 2: Execute the incident triage program

```bash
python scripts/triage_incidents.py
```

### Step 3: Execute the validation program

```bash
python scripts/validate_triage.py
```

### Step 4: Inspect the generated results

The triage results are saved in:

```text
output/triage_notes.csv
```

The validation evidence is saved in:

```text
evidence/validation-results.csv
```

## 8. Triage Results

The program processed 24 simulated alerts.

| Priority  | Severity | Number of Alerts |
| --------- | -------- | ---------------: |
| P1        | High     |                6 |
| P2        | Medium   |               10 |
| P3        | Low      |                8 |
| **Total** |          |           **24** |

The generated triage report contains:

- Original alert information.
- Assigned investigation priority.
- Triage rationale.
- Recommended investigation action.
- Uncertainty associated with each alert.

## 9. Validation Testing

Three validation scenarios are implemented:

| Test ID | Test Case              | Expected Result            |
| ------- | ---------------------- | -------------------------- |
| T01     | Normal input           | Accept valid alerts        |
| T02     | Missing or empty input | Reject empty input         |
| T03     | Constraint violation   | Reject duplicate alert IDs |

Validation results are recorded in `evidence/validation-results.csv`.

## 10. Limitations

- The project uses synthetic practice data.
- The dataset does not establish actual cybersecurity incidents.
- No real production systems or external networks are accessed.
- Priority assignment is based on the supplied severity field.
- Additional logs and forensic evidence would be required to confirm an actual compromise.

## 11. Conclusion

This project demonstrates a basic incident triage workflow using Python.

It provides practical experience in security alert analysis, priority assignment, validation testing, evidence documentation, and structured incident investigation.

The project demonstrates how automated triage can help security analysts organize alerts and identify which activities require further investigation.

---

**Project:** Task 3 – Triage Simulated Incident  
**Domain:** Cybersecurity – Incident Response  
**Organization:** SWYNEX TECHNOLOGY  
**Environment:** Synthetic Authorized Practice Lab
