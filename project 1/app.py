import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.pipeline import run_pipeline
from src.llm_explainer import explain
from src.config import DATA_PATH

# 1. Page Config
st.set_page_config(page_title="GuardianAI | Fraud Monitor", page_icon="🛡️", layout="wide")

# Custom Styling
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# 2. Data Loading (with forced type fix)
@st.cache_data
def load_and_process():
    df = run_pipeline(DATA_PATH)
    # CRITICAL: Force fraud column to integer for Seaborn palettes
    df["fraud"] = df["fraud"].astype(int)
    return df

df = load_and_process()

# 3. Sidebar Filters
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/shield.png", width=80)
    st.title("Control Center")
    st.divider()
    
    st.subheader("🎯 Target Analysis")
    search_query = st.text_input("Search ID (Account/Transaction)", "")
    
    st.subheader("📊 Filters")
    channel_opt = st.multiselect("Select Channel", df["Channel"].unique(), default=df["Channel"].unique())
    amt_range = st.slider("Amount Range ($)", 0, int(df["TransactionAmount"].max()), (0, 2000))

# Filtering Logic
filtered_df = df[
    (df["Channel"].isin(channel_opt)) & 
    (df["TransactionAmount"].between(amt_range[0], amt_range[1]))
]

if search_query:
    filtered_df = filtered_df[
        (filtered_df["AccountID"].str.contains(search_query, case=False)) | 
        (filtered_df["TransactionID"].str.contains(search_query, case=False))
    ]

# 4. Main Interface
st.title("🛡️ GuardianAI: Fraud Detection System")
st.caption("Advanced Anomaly Detection for Banking Transactions using Isolation Forest & Gemini 1.5 Flash")

# KPI Row
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Data", len(df))
kpi2.metric("Filtered View", len(filtered_df))
kpi3.metric("Detected Frauds", filtered_df["fraud"].sum(), delta_color="inverse")
kpi4.metric("Risk Level", f"{(filtered_df['fraud'].mean()*100):.1f}%")

# 5. Tabs
tab_viz, tab_data, tab_ai = st.tabs(["📊 Visual Analytics", "📑 Transaction Logs", "🤖 AI Investigator"])

with tab_viz:
    sns.set_theme(style="whitegrid")
    col1, col2 = st.columns(2)

    with col1:
        st.write("### Anomaly Cluster Analysis")
        fig, ax = plt.subplots(figsize=(8, 5))
        # Fixed: Palette uses integer keys
        sns.scatterplot(
            data=filtered_df, x="TransactionAmount", y="LoginAttempts", 
            hue="fraud", palette={0: "#3498db", 1: "#e74c3c", "0": "#3498db", "1": "#e74c3c"}, 
            alpha=0.7, size="fraud", sizes=(20, 100), ax=ax
        )
        ax.set_title("Amount vs. Login Attempts")
        st.pyplot(fig)

    with col2:
        st.write("### Transaction Duration Patterns")
        fig, ax = plt.subplots(figsize=(8, 5))
        # Fixed: Palette uses integer keys
        sns.boxplot(
            data=filtered_df, x="fraud", y="TransactionDuration", 
            palette={0: "#3498db", 1: "#e74c3c", "0": "#3498db", "1": "#e74c3c"}, ax=ax
        )
        ax.set_xticklabels(["Normal", "Fraud"])
        ax.set_title("Speed of Transaction (Duration)")
        st.pyplot(fig)

    st.write("### Occupational Risk Distribution")
    # Fixed: Corrected this chart to show Bar Chart instead of Boxplot
    fig, ax = plt.subplots(figsize=(10, 4))
    occ_fraud = filtered_df[filtered_df["fraud"] == 1]["CustomerOccupation"].value_counts()
    if not occ_fraud.empty:
        sns.barplot(x=occ_fraud.values, y=occ_fraud.index, color="#e74c3c", ax=ax)
        ax.set_title("Fraud Count by Occupation")
        st.pyplot(fig)
    else:
        st.info("No frauds detected to display occupational breakdown.")

with tab_data:
    st.write("### High-Risk Transactions (Sorted by Amount)")
    high_risk = filtered_df[filtered_df["fraud"] == 1].sort_values(by="TransactionAmount", ascending=False)
    st.dataframe(high_risk, use_container_width=True)
    
    st.download_button(
        label="📥 Export Fraud Report (CSV)",
        data=high_risk.to_csv(index=False),
        file_name="detected_frauds.csv",
        mime="text/csv"
    )

with tab_ai:
    st.subheader("🔍 Contextual Reasoning")
    frauds_list = filtered_df[filtered_df["fraud"] == 1]
    
    if not frauds_list.empty:
        selected_id = st.selectbox("Select Transaction ID", frauds_list["TransactionID"])
        row_data = frauds_list[frauds_list["TransactionID"] == selected_id].iloc[0]
        
        c1, c2 = st.columns([1, 2])
        with c1:
            st.write("**Transaction Summary:**")
            st.json(row_data[["TransactionAmount", "LoginAttempts", "Channel", "Location"]].to_dict())
            
        with c2:
            if st.button("✨ Generate AI Explanation"):
                with st.spinner("Analyzing patterns..."):
                    explanation = explain(row_data.to_dict())
                    st.chat_message("assistant").write(explanation)
    else:
        st.warning("No anomalies detected in the current filtered view.")