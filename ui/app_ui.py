import streamlit as st
import pandas as pd

from agents.parser_agent import parse_logs
from agents.classifier_agent import classify_issues
from agents.rootcause_agent import find_root_cause
from agents.recommendation_agent import get_recommendation
from agents.storage_agent import read_storage_events
from agents.analytics_agent import count_severity

from db.db_service import create_database
from db.db_service import save_root_cause
from db.db_service import get_all_diagnostics

create_database()

st.set_page_config(
    page_title="Firmware Diagnostics",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Agentic AI Firmware & Storage Diagnostic Platform")

log_file = st.text_input(
    "Enter Log File Path",
    value="data/firmware_logs.txt"
)

if st.button("Analyze"):

    issues = parse_logs(log_file)

    classified_issues = classify_issues(issues)

    root_cause = find_root_cause(classified_issues)

    save_root_cause(root_cause)

    recommendations = get_recommendation(root_cause)

    st.subheader("Detected Issues")

    for category, issue in classified_issues:
        st.write(f"**{category}** : {issue}")

    st.subheader("Root Cause")
    st.success(root_cause)

    st.subheader("Recommendations")

    for rec in recommendations:
        st.write(f"✅ {rec}")

    st.subheader("Storage Events")

    events = read_storage_events()

    events_df = pd.DataFrame(events)

    st.dataframe(
        events_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Severity Analytics")

    severity = count_severity(events)

    col1, col2, col3 = st.columns(3)

    col1.metric("HIGH", severity["HIGH"])
    col2.metric("MEDIUM", severity["MEDIUM"])
    col3.metric("LOW", severity["LOW"])

    st.subheader("Diagnostic History")

    history = get_all_diagnostics()

    history_df = pd.DataFrame(
        history,
        columns=["ID", "Root Cause"]
    )

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )