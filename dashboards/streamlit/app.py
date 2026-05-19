"""
Streamlit Dashboard for Agentic Business Intelligence System.

Provides a web-based dashboard to interact with the BI system.
"""

import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Agentic BI Dashboard",
    page_icon="📊",
    layout="wide"
)

# API endpoint
API_BASE_URL = "http://localhost:8002"

st.title("📊 Agentic Business Intelligence Dashboard")
st.markdown("---")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Query", "Insights", "Reports", "Status"])

if page == "Query":
    st.header("🔍 Business Query")
    
    query_text = st.text_area("Enter your business question:", 
        placeholder="e.g., What are the sales trends for the last quarter?")
    
    col1, col2 = st.columns([1, 5])
    with col1:
        if st.button("Submit Query", type="primary"):
            if query_text:
                with st.spinner("Processing your query..."):
                    try:
                        response = requests.post(f"{API_BASE_URL}/query/", 
                            json={"query": query_text})
                        if response.status_code == 200:
                            result = response.json()
                            st.success("Query processed successfully!")
                            st.json(result)
                        else:
                            st.error(f"Error: {response.text}")
                    except Exception as e:
                        st.error(f"Connection error: {e}")
            else:
                st.warning("Please enter a query")

elif page == "Insights":
    st.header("💡 Business Insights")
    
    col1, col2 = st.columns(2)
    with col1:
        data_source = st.text_input("Data Source (optional)", 
            placeholder="e.g., sales_database")
    with col2:
        insight_type = st.selectbox("Insight Type", 
            ["general", "trend", "anomaly", "correlation", "prediction"])
    
    if st.button("Generate Insights", type="primary"):
        with st.spinner("Generating insights..."):
            try:
                payload = {}
                if data_source:
                    payload["data_source"] = data_source
                payload["insight_type"] = insight_type
                
                response = requests.post(f"{API_BASE_URL}/insights/", json=payload)
                if response.status_code == 200:
                    result = response.json()
                    st.success("Insights generated!")
                    
                    for insight in result.get("insights", []):
                        with st.expander(f"📌 {insight.get('title', 'Insight')}"):
                            st.write(insight.get('description', ''))
                            st.metric("Confidence", f"{insight.get('confidence', 0):.2%}")
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Connection error: {e}")

elif page == "Reports":
    st.header("📄 Report Generation")
    
    title = st.text_input("Report Title", 
        placeholder="e.g., Q4 Sales Performance Report")
    
    sections = st.multiselect("Select Sections",
        ["executive_summary", "sales_trends", "customer_analysis", 
         "recommendations", "financial_metrics"])
    
    format_type = st.selectbox("Report Format", ["pdf", "docx", "html"])
    
    if st.button("Generate Report", type="primary"):
        if title and sections:
            with st.spinner("Generating report..."):
                try:
                    response = requests.post(f"{API_BASE_URL}/reports/", json={
                        "title": title,
                        "sections": sections,
                        "data_sources": ["default"],
                        "format": format_type
                    })
                    if response.status_code == 200:
                        result = response.json()
                        st.success("Report generated successfully!")
                        st.json(result)
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection error: {e}")
        else:
            st.warning("Please provide a title and select sections")

elif page == "Status":
    st.header("🔧 System Status")
    
    if st.button("Check Health", type="primary"):
        try:
            response = requests.get(f"{API_BASE_URL}/health")
            if response.status_code == 200:
                st.success("✅ System is healthy!")
                st.json(response.json())
        except Exception as e:
            st.error(f"❌ System is not reachable: {e}")
    
    if st.button("Get Status"):
        try:
            response = requests.get(f"{API_BASE_URL}/status")
            if response.status_code == 200:
                status = response.json()
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Status", status.get("status", "unknown"))
                with col2:
                    st.metric("Active Agents", status.get("active_agents", 0))
                with col3:
                    st.metric("Queries Processed", status.get("queries_processed", 0))
                st.json(status)
        except Exception as e:
            st.error(f"Error: {e}")

# Footer
st.markdown("---")
st.markdown("*Agentic Business Intelligence System v1.0.0*")