
import pandas as pd
from pathlib import Path
from datetime import datetime, timezone

# ==================================================
# 1. PROJECT PATHS AND CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"

OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_FILE = OUTPUT_DIR / "response_playbook.md"

REQUIRED_COLUMNS = [
    "alert_id",
    "timestamp",
    "asset",
    "event",
    "severity",
    "source"
]

VALID_SEVERITIES = ["high", "medium", "low"]

# ==================================================
# 2. EVENT RESPONSE PROCEDURES
# ==================================================

RESPONSE_PROCEDURES = {

    "login_failed": {
        "description": (
            "An authentication attempt failed. "
            "Repeated failures may indicate suspicious "
            "access activity."
        ),

        "investigation": [
            "Review authentication logs.",
            "Identify affected accounts and assets.",
            "Check for repeated failed login attempts.",
            "Examine available timestamps and event sources.",
            "Look for evidence of successful access following failures."
        ],

        "containment": [
            "Recommend additional authentication monitoring.",
            "Consider temporary account protection measures "
            "if compromise indicators are identified.",
            "Recommend restricting suspicious access through "
            "authorized security procedures."
        ],

        "escalation": (
            "Escalate to the security team if repeated failures, "
            "suspicious access patterns, or additional compromise "
            "indicators are identified."
        )
    },

    "policy_denied": {
        "description": (
            "An attempted action was denied by an existing "
            "security policy."
        ),

        "investigation": [
            "Identify the affected asset.",
            "Review the policy responsible for denying the action.",
            "Examine the event source and timestamp.",
            "Determine whether the denied activity was expected.",
            "Check for repeated or unusual policy violations."
        ],

        "containment": [
            "Maintain the existing security policy.",
            "Do not bypass or disable security controls.",
            "Recommend additional restrictions if suspicious "
            "activity is confirmed."
        ],

        "escalation": (
            "Escalate repeated or suspicious policy violations "
            "to the security team for further investigation."
        )
    },

    "health_check": {
        "description": (
            "A system health monitoring event was recorded. "
            "Additional investigation may be necessary if "
            "service degradation or abnormal behavior is suspected."
        ),

        "investigation": [
            "Verify system and service availability.",
            "Review related health-monitoring records.",
            "Identify whether the event is isolated or recurring.",
            "Examine other alerts associated with the same asset.",
            "Determine whether operational or security issues "
            "may be involved."
        ],

        "containment": [
            "Recommend isolating an affected system only when "
            "security compromise is supported by evidence.",
            "Preserve relevant monitoring records.",
            "Recommend coordination with the responsible "
            "technical team."
        ],

        "escalation": (
            "Escalate significant service disruptions or "
            "indicators of security-related system compromise."
        )
    }
}

# ==================================================
# 3. INPUT VALIDATION
# ==================================================

def validate_input(df):

    if df.empty:
        raise ValueError("Input file contains no records.")

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError(
            "Input contains missing required values."
        )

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
        raise ValueError(
            "Input contains invalid severity values."
        )

    timestamps = pd.to_datetime(
        df["timestamp"],
        utc=True,
        errors="coerce"
    )

    if timestamps.isna().any():
        raise ValueError(
            "Input contains invalid timestamps."
        )

    unsupported_events = (
        set(df["event"]) - set(RESPONSE_PROCEDURES)
    )

    if unsupported_events:
        raise ValueError(
            f"Unsupported event types: {unsupported_events}"
        )

    print("Input validation: PASS")

# ==================================================
# 4. GENERATE ALERT SUMMARY
# ==================================================

def generate_alert_summary(df):

    total_alerts = len(df)

    total_assets = df["asset"].nunique()

    event_summary = (
        df["event"]
        .value_counts()
        .to_dict()
    )

    severity_summary = (
        df["severity"]
        .str.lower()
        .value_counts()
        .to_dict()
    )

    return (
        total_alerts,
        total_assets,
        event_summary,
        severity_summary
    )

# ==================================================
# 5. GENERATE RESPONSE PLAYBOOK
# ==================================================

def generate_playbook(df):

    (
        total_alerts,
        total_assets,
        event_summary,
        severity_summary
    ) = generate_alert_summary(df)

    generated_at = datetime.now(
        timezone.utc
    ).strftime("%Y-%m-%d %H:%M UTC")

    lines = []

    def add(text=""):
        lines.append(text)

    # ----------------------------------------------
    # PROJECT OVERVIEW
    # ----------------------------------------------

    add("# INCIDENT RESPONSE PLAYBOOK")
    add()
    add("## 1. Project Overview")
    add()

    add(
        "This document defines defensive incident response "
        "procedures for a fictional cybersecurity practice lab."
    )

    add(
        "The objective is to provide investigation, containment, "
        "escalation, evidence preservation and recovery guidance "
        "for the simulated security alerts."
    )

    add()
    add(f"**Total alerts analyzed:** {total_alerts}")
    add(f"**Distinct assets:** {total_assets}")
    add(f"**Generated:** {generated_at}")
    add("**Environment:** Synthetic authorized practice lab")
    add()

    # ----------------------------------------------
    # SCOPE
    # ----------------------------------------------

    add("## 2. Scope and Authorization")
    add()

    add("- Only supplied synthetic practice data is used.")
    add("- No production systems are accessed.")
    add("- No real accounts or external networks are tested.")
    add("- All containment actions are recommendations only.")
    add("- No live system modification is performed.")
    add()

    # ----------------------------------------------
    # ALERT SUMMARY
    # ----------------------------------------------

    add("## 3. Alert Summary")
    add()

    add("### 3.1 Alerts by Severity")
    add()
    add("| Severity | Number of Alerts |")
    add("|---|---:|")

    for severity in ["high", "medium", "low"]:
        count = severity_summary.get(severity, 0)
        add(f"| {severity.upper()} | {count} |")

    add()
    add("### 3.2 Alerts by Event Type")
    add()
    add("| Event | Number of Alerts |")
    add("|---|---:|")

    for event, count in sorted(event_summary.items()):
        add(f"| {event} | {count} |")

    add()

    # ----------------------------------------------
    # PRIORITY AND ESCALATION
    # ----------------------------------------------

    add("## 4. Priority and Escalation")
    add()

    add(
        "The following priority mapping is a proposed procedure "
        "for this fictional exercise. It uses the supplied "
        "severity as the initial triage indicator."
    )

    add()
    add("| Severity | Priority | Response |")
    add("|---|---|---|")
    add(
        "| High | P1 | Prompt security analyst review "
        "and escalation assessment |"
    )
    add(
        "| Medium | P2 | Further investigation and "
        "monitoring |"
    )
    add(
        "| Low | P3 | Routine review and documentation |"
    )

    add()
    add(
        "Priority must be reassessed if new evidence changes "
        "the assessed impact or urgency."
    )
    add()

    # ----------------------------------------------
    # EVENT-SPECIFIC PROCEDURES
    # ----------------------------------------------

    add("## 5. Event-Specific Response Procedures")
    add()

    for event, procedure in RESPONSE_PROCEDURES.items():

        event_df = df[df["event"] == event]

        add(f"### 5.{list(RESPONSE_PROCEDURES).index(event) + 1} {event.upper()}")
        add()

        add(f"**Description:** {procedure['description']}")
        add()

        add(f"**Observed alerts:** {len(event_df)}")
        add()

        add(
            "**Affected assets:** "
            + ", ".join(sorted(event_df["asset"].unique()))
        )

        add()
        add("**Relevant alert IDs:**")

        for alert_id in event_df["alert_id"]:
            add(f"- {alert_id}")

        add()
        add("**Investigation procedures:**")

        for action in procedure["investigation"]:
            add(f"- {action}")

        add()
        add("**Defensive containment recommendations:**")

        for action in procedure["containment"]:
            add(f"- {action}")

        add()
        add("**Escalation criteria:**")
        add(procedure["escalation"])
        add()

    # ----------------------------------------------
    # EVIDENCE PRESERVATION
    # ----------------------------------------------

    add("## 6. Evidence Preservation")
    add()

    evidence_actions = [
        "Preserve original alert records.",
        "Record alert IDs, timestamps, assets and sources.",
        "Maintain the integrity of collected evidence.",
        "Document investigation findings and decisions.",
        "Record the identity and role of the person "
        "handling evidence, where applicable.",
        "Maintain an evidence handling log."
    ]

    for action in evidence_actions:
        add(f"- {action}")

    add()

    # ----------------------------------------------
    # RECOVERY
    # ----------------------------------------------

    add("## 7. Recovery Recommendations")
    add()

    recovery_actions = [
        "Confirm that the cause of the incident has been addressed.",
        "Restore affected services using authorized procedures.",
        "Verify system availability and security controls.",
        "Monitor systems for recurring suspicious activity.",
        "Document recovery actions and outstanding risks."
    ]

    for action in recovery_actions:
        add(f"- {action}")

    add()

    # ----------------------------------------------
    # COMMUNICATION AND ESCALATION
    # ----------------------------------------------

    add("## 8. Communication and Escalation")
    add()

    add(
        "Security analysts should document findings and notify "
        "the appropriate security or technical team according "
        "to the organization's approved escalation procedures."
    )

    add()
    add("Escalation records should include:")
    add()

    for item in [
        "Alert ID and timestamp.",
        "Affected asset.",
        "Event type and supplied severity.",
        "Investigation findings.",
        "Evidence collected.",
        "Recommended response.",
        "Outstanding uncertainties."
    ]:
        add(f"- {item}")

    add()

    # ----------------------------------------------
    # POST-INCIDENT REVIEW
    # ----------------------------------------------

    add("## 9. Post-Incident Review")
    add()

    for item in [
        "Review the incident timeline.",
        "Evaluate the effectiveness of the response.",
        "Identify gaps in monitoring and security controls.",
        "Document lessons learned.",
        "Recommend improvements to response procedures."
    ]:
        add(f"- {item}")

    add()

    # ----------------------------------------------
    # ASSUMPTIONS AND LIMITATIONS
    # ----------------------------------------------

    add("## 10. Assumptions and Limitations")
    add()

    limitations = [
        "All supplied records are synthetic.",
        "The dataset does not establish actual security breaches.",
        "The supplied severity is used as the initial priority indicator.",
        "The dataset does not provide complete authentication "
        "or forensic evidence.",
        "Asset ownership information is not specified.",
        "Containment and recovery procedures are recommendations "
        "and have not been executed.",
        "Additional logs and investigation would be required "
        "to confirm a real incident."
    ]

    for limitation in limitations:
        add(f"- {limitation}")

    add()

    # ----------------------------------------------
    # CONCLUSION
    # ----------------------------------------------

    add("## 11. Conclusion")
    add()

    add(
        "This playbook provides structured defensive guidance "
        "for handling the simulated security events. It supports "
        "consistent investigation, evidence preservation, "
        "escalation and recovery planning."
    )

    add()
    add("---")
    add()
    add("**Project:** Task 4 - Write Response Playbook")
    add("**Organization:** SWYNEX TECHNOLOGY")
    add("**Domain:** Cybersecurity - Incident Response")
    add("**Data classification:** Synthetic practice data")

    return "\n".join(lines)

# ==================================================
# 6. MAIN EXECUTION
# ==================================================

def main():

    try:

        print("=" * 55)
        print("INCIDENT RESPONSE PLAYBOOK GENERATOR")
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

        playbook = generate_playbook(df)

        OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        OUTPUT_FILE.write_text(
            playbook,
            encoding="utf-8"
        )

        print("\nPLAYBOOK SUMMARY")
        print("-" * 35)

        print("Total alerts:", len(df))
        print("Distinct assets:", df["asset"].nunique())

        print("\nEvent distribution:")

        print(
            df["event"]
            .value_counts()
            .to_string()
        )

        print("\nSeverity distribution:")

        print(
            df["severity"]
            .str.lower()
            .value_counts()
            .to_string()
        )

        print("\nResponse playbook successfully generated:")
        print(OUTPUT_FILE)

        print("\nPlaybook generation completed.")

    except Exception as error:

        print("\nERROR:", error)
        raise

if __name__ == "__main__":
    main()