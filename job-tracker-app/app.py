import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Config
st.set_page_config(page_title="Ahmedabad Job Tracker", layout="wide")
st.title("📊 Ahmedabad Data Science Job Market")
st.markdown("This dashboard shows live job insights from the Adzuna API.")

# 2. Load the Data
try:
    df = pd.read_csv("Ahmedabad_Latest.csv")
    
    # --- UI SIDEBAR FILTERS ---
    st.sidebar.header("Filter Results")
    level = st.sidebar.multiselect("Select Seniority:", 
                                   options=df["Seniority"].unique(), 
                                   default=df["Seniority"].unique())
    
    filtered_df = df[df["Seniority"].isin(level)]

    # --- KPI METRICS ---
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Jobs", len(filtered_df))
    # Filter out 0 for a more accurate average salary
    avg_sal = filtered_df[filtered_df['Salary'] > 0]['Salary'].mean()
    col2.metric("Avg Salary (Reported)", f"₹{avg_sal:,.0f}" if not pd.isna(avg_sal) else "N/A")
    col3.metric("Top Company", filtered_df['Company'].mode()[0] if not filtered_df.empty else "N/A")

    # --- VISUALS ---
    st.subheader("Jobs by Seniority Level")
    fig = px.bar(filtered_df['Seniority'].value_counts(), 
                 labels={'value': 'Count', 'index': 'Level'},
                 color_discrete_sequence=['#00CC96'])
    st.plotly_chart(fig, use_container_width=True)

    # --- THE DATA TABLE ---
    st.subheader("Raw Job Listings")
    st.dataframe(filtered_df, use_container_width=True)

except FileNotFoundError:
    st.error("Please run your job_tracker.py first to generate the CSV file!")