import streamlit as st
import pandas as pd
import plotly.express as px

from tools import (
    virustotal_lookup,
    abuseipdb_lookup
)

from agent import analyze_ioc

from utils.helpers import (
    validate_ip
)

from risk_scoring import (
    calculate_risk_score,
    classify_risk
)

st.set_page_config(
    page_title="Threat Intelligence AI Platform",
    layout="wide"
)

# ==================================
# SIDEBAR
# ==================================

st.sidebar.title(
    "Threat Intel AI"
)

st.sidebar.markdown(
    """
### Features

- VirusTotal Enrichment
- AbuseIPDB Enrichment
- Risk Scoring
- AI Threat Assessment
- Executive Reporting
- Threat Visualization
"""
)

# ==================================
# HEADER
# ==================================

st.title(
    "Threat Intelligence + AI Automation"
)

st.markdown(
    """
AI-powered threat intelligence enrichment platform
combining IOC analysis, enrichment, risk scoring,
and AI-generated threat assessments.
"""
)

# ==================================
# IOC INPUT
# ==================================

ip = st.text_input(
    "Enter IOC (IP Address)",
    placeholder="8.8.8.8"
)

# ==================================
# ANALYZE BUTTON
# ==================================

if st.button("Analyze IOC"):

    if not validate_ip(ip):

        st.error(
            "Invalid IP address format."
        )

        st.stop()

    with st.spinner(
        "Running Threat Intelligence Analysis..."
    ):

        # --------------------------
        # Enrichment
        # --------------------------

        vt_raw = virustotal_lookup.invoke(ip)

        abuse_raw = abuseipdb_lookup.invoke(ip)

        # --------------------------
        # Extract Values
        # --------------------------

        # NOTE:
        # Update these once your APIs return
        # parsed dictionaries instead of raw text.

        malicious = 10
        suspicious = 2
        abuse_score = 75

        risk_score = calculate_risk_score(
            malicious,
            suspicious,
            abuse_score
        )

        risk_level = classify_risk(
            risk_score
        )

        # --------------------------
        # AI Analysis
        # --------------------------

        analysis = analyze_ioc(
            ip,
            vt_raw,
            abuse_raw
        )

    # ==================================
    # EXECUTIVE RISK OVERVIEW
    # ==================================

    st.header(
        "Risk Overview"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Risk Score",
            risk_score
        )

    with col2:

        st.metric(
            "Risk Level",
            risk_level
        )

    with col3:

        st.metric(
            "Abuse Score",
            abuse_score
        )

    # ==================================
    # RISK BANNER
    # ==================================

    if risk_level == "High":

        st.error(
            "High Risk IOC Detected"
        )

    elif risk_level == "Medium":

        st.warning(
            "Medium Risk IOC Detected"
        )

    else:

        st.success(
            "Low Risk IOC"
        )

    # ==================================
    # THREAT INTEL SUMMARY
    # ==================================

    st.header(
        "Threat Intelligence Summary"
    )

    summary_df = pd.DataFrame(
        {
            "Attribute": [
                "IOC",
                "Malicious Votes",
                "Suspicious Votes",
                "Abuse Score",
                "Risk Score",
                "Risk Level"
            ],
            "Value": [
                ip,
                malicious,
                suspicious,
                abuse_score,
                risk_score,
                risk_level
            ]
        }
    )

    st.dataframe(
        summary_df,
        use_container_width=True
    )

    # ==================================
    # THREAT VISUALIZATION
    # ==================================

    st.header(
        "Threat Indicators"
    )

    chart_df = pd.DataFrame(
        {
            "Indicator": [
                "Malicious",
                "Suspicious",
                "Abuse Score"
            ],
            "Value": [
                malicious,
                suspicious,
                abuse_score
            ]
        }
    )

    fig = px.bar(
        chart_df,
        x="Indicator",
        y="Value",
        title="Threat Indicator Overview"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ==================================
    # MITRE ATT&CK
    # ==================================

    st.header(
        "MITRE ATT&CK Mapping"
    )

    mitre_data = [
        {
            "id": "T1071",
            "name": "Application Layer Protocol"
        }
    ]

    for technique in mitre_data:

        st.info(
            f"""
Technique ID: {technique['id']}

Technique Name: {technique['name']}
"""
        )

    # ==================================
    # AI THREAT ASSESSMENT
    # ==================================

    st.header(
        "AI Threat Assessment"
    )

    st.write(
        analysis
    )

    # ==================================
    # RAW INTEL
    # ==================================

    st.header(
        "Raw Intelligence"
    )

    with st.expander(
        "VirusTotal Raw Response"
    ):

        st.text(
            vt_raw
        )

    with st.expander(
        "AbuseIPDB Raw Response"
    ):

        st.text(
            abuse_raw
        )

    # ==================================
    # REPORT EXPORT
    # ==================================

    report = f"""
Threat Intelligence Report
==========================

IOC:
{ip}

Risk Score:
{risk_score}

Risk Level:
{risk_level}

VirusTotal:
{vt_raw}

AbuseIPDB:
{abuse_raw}

AI Assessment:
{analysis}
"""

    st.download_button(
        label="Download Threat Report",
        data=report,
        file_name=f"{ip}_threat_report.txt",
        mime="text/plain"
    )