# ==============================================================================
# NimbusAI Data Analyst Intern Take-Home Challenge
# Focus Area: Option B - Product Usage & Feature Adoption
# Task 4: Interactive Dashboard
# ==============================================================================
# Instructions:
# Run this dashboard locally using the command:
# pip install streamlit pandas plotly
# python -m streamlit run dashboard_app.py
# ==============================================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import datetime

# Set page config
st.set_page_config(page_title="NimbusAI Product Usage Dashboard", layout="wide", initial_sidebar_state="expanded")

# Custom UI Styling for a premium, organic feel
st.markdown("""
<style>
    /* Transparent Backgrounds & Premium Sidebar */
    .stApp {
        background-color: #F8FAFC;
    }
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }
    
    /* Elegant Multiselect Pill Tags */
    .stMultiSelect [data-baseweb="tag"] {
        background-color: #EEF2FF !important;
        color: #4F46E5 !important;
        border: 1px solid #C7D2FE !important;
        border-radius: 9999px !important; /* Fully rounded pill shape */
        padding: 4px 12px !important;
        font-weight: 600;
        font-size: 13px !important;
        transition: all 0.2s ease;
    }
    
    .stMultiSelect [data-baseweb="tag"]:hover {
        background-color: #E0E7FF !important;
        transform: translateY(-1px);
        box-shadow: 0 2px 4px rgba(79, 70, 229, 0.1);
    }
    
    /* Clean Input Fields */
    div[data-baseweb="select"] > div, div[data-baseweb="input"] {
        border-radius: 8px !important;
        border: 1px solid #E2E8F0 !important;
        background-color: #F8FAFC !important;
    }
    
    /* Floating Metric Cards */
    [data-testid="stMetric"] {
        background-color: #ffffff;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 20px 24px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    
    [data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 20px -5px rgba(0, 0, 0, 0.08); /* Hover highlight */
    }
    
    [data-testid="stMetricValue"] {
        color: #0F172A;
        font-weight: 800;
        font-size: 2.2rem;
    }
    
    /* Dashboard Headers */
    h1 {
        font-weight: 800 !important;
        color: #0F172A !important;
        letter-spacing: -0.025em;
    }
    
    hr {
        border-color: #E2E8F0 !important;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 1. GENERATE MOCK DATA FOR DASHBOARD
# ==========================================
@st.cache_data
def load_data():
    # Mock SQL Customer Data
    df_customers = pd.DataFrame({
        'customer_id': range(1, 101),
        'plan_tier': ['Free'] * 40 + ['Starter'] * 30 + ['Professional'] * 20 + ['Enterprise'] * 10,
        'churned': [True]*15 + [False]*85,
        'segment': ['At Risk']*20 + ['Casual Users']*40 + ['Core Users']*30 + ['Power Users']*10
    })
    
    # Mock Event Data (Aggregated Feature Usage)
    df_features = pd.DataFrame({
        'feature': ['sso_integration', 'ai_task_suggest', 'custom_reports', 'api_access', 'mobile_app'],
        'dau': [450, 1200, 300, 150, 2000],
        'retention_7d_pct': [85.5, 92.0, 75.0, 60.5, 45.0]
    })
    
    # Mock Funnel Data
    df_funnel = pd.DataFrame({
        'stage': ['Signup', 'First Login', 'Workspace Created', 'First Project', 'Invited Teammate'],
        'users': [5000, 4800, 4100, 3800, 1200]
    })
    
    # Mock Churn by Feature (SQL + Mongo Combined output from Task 3)
    df_churn_feature = pd.DataFrame({
        'feature_status': ['Used SSO (Mongo)', 'Never Used SSO (Mongo)'],
        'churn_rate_pct': [4.5, 18.2] # Churn comes from SQL
    })
    
    # Mock Time Series Data for 5th Visualization
    dates = pd.date_range(start='2026-02-14', end='2026-03-14')
    df_trends = pd.DataFrame({
        'date': dates,
        'active_users': [4000 + i*50 + (i%5)*200 for i in range(len(dates))],
        'new_signups': [100 + i*5 + (i%3)*20 for i in range(len(dates))]
    })
    
    return df_customers, df_features, df_funnel, df_churn_feature, df_trends

df_customers, df_features, df_funnel, df_churn_feature, df_trends = load_data()


# ==========================================
# 2. SIDEBAR FILTERS
# ==========================================
st.sidebar.markdown('<h2><span style="color:#4F46E5">⚙️</span> Control Panel</h2>', unsafe_allow_html=True)
st.sidebar.markdown('<p style="color:#64748B; font-size:14px; margin-bottom: 24px;">Dynamically cross-filter the dashboard metrics below.</p>', unsafe_allow_html=True)

# Filter 1: Plan Tier
all_tiers = df_customers['plan_tier'].unique().tolist()
selected_tiers = st.sidebar.multiselect("Select Plan Tier", options=all_tiers, default=all_tiers)

# Filter 2: Segment
all_segments = df_customers['segment'].unique().tolist()
selected_segments = st.sidebar.multiselect("Select Customer Segment", options=all_segments, default=all_segments)

# Filter 3: Date Range Focus
min_date = df_trends['date'].min().date()
max_date = df_trends['date'].max().date()
selected_dates = st.sidebar.date_input("Select Date Range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

if len(selected_dates) == 2:
    start_date, end_date = selected_dates
    filtered_trends = df_trends[(df_trends['date'].dt.date >= start_date) & (df_trends['date'].dt.date <= end_date)]
else:
    filtered_trends = df_trends

# Apply Filters computationally (for the charts that depend on customer level data)
filtered_customers = df_customers[
    (df_customers['plan_tier'].isin(selected_tiers)) & 
    (df_customers['segment'].isin(selected_segments))
]

# ==========================================
# 3. DASHBOARD HEADER & KPIs
# ==========================================
st.title("NimbusAI: Product Usage & Feature Adoption")
st.markdown("Dashboard for VP of Product & Head of Customer Success | Focus Area B")

st.markdown("---")

# Calculate KPIs dynamically based on filter
total_active = len(filtered_customers[filtered_customers['churned'] == False])
total_churned = len(filtered_customers[filtered_customers['churned'] == True])
churn_rate = (total_churned / len(filtered_customers) * 100) if len(filtered_customers) > 0 else 0

# Mock average sessions for visual purposes
avg_monthly_sessions = 14.5 if len(selected_tiers) > 2 else 8.2 

col1, col2, col3 = st.columns(3)
col1.metric("Active Customers (Filtered)", f"{total_active:,}")
col2.metric("Avg Monthly Sessions per User", f"{avg_monthly_sessions}")
col3.metric("Filtered Churn Rate", f"{churn_rate:.1f}%", delta=f"{churn_rate - 12.0:.1f}% vs Goal" if churn_rate else "0", delta_color="inverse")

st.markdown("---")

# ==========================================
# 4. VISUALIZATIONS
# ==========================================
colA, colB = st.columns(2)

with colA:
    # VIZ 1: Feature Adoption vs Retention (Scatter)
    st.subheader("1. Feature Engagement vs Retention")
    fig_scatter = px.scatter(
        df_features, x='feature', y='retention_7d_pct', size='dau', color='dau',
        hover_name='feature', size_max=40,
        labels={'retention_7d_pct': '7-Day Retention (%)', 'feature': 'Product Feature', 'dau': 'Daily Active Users (Size)'},
        title="Which features drive retention most effectively?"
    )
    fig_scatter.update_layout(showlegend=False)
    st.plotly_chart(fig_scatter)

with colB:
    # VIZ 2: Funnel Drop-off (Funnel Chart)
    st.subheader("2. User Onboarding Funnel")
    fig_funnel = go.Figure(go.Funnel(
        y = df_funnel['stage'],
        x = df_funnel['users'],
        textinfo = "value+percent initial"
    ))
    fig_funnel.update_layout(title="Where are users dropping off?")
    st.plotly_chart(fig_funnel)

colC, colD = st.columns(2)

with colC:
    # VIZ 3: Segment Distribution (Donut Chart) - reacts to filters
    st.subheader("3. Customer Segment Distribution")
    seg_counts = filtered_customers['segment'].value_counts().reset_index()
    seg_counts.columns = ['segment', 'count']
    if len(seg_counts) > 0:
        fig_pie = px.pie(seg_counts, names='segment', values='count', hole=0.4, title="User Health Breakdown")
        st.plotly_chart(fig_pie)
    else:
        st.warning("No data for current filters.")

with colD:
    # VIZ 4: Cross-DB Insight (Bar Chart)
    st.subheader("4. Churn by Feature Usage (SQL + Mongo Combined)")
    fig_bar = px.bar(
        df_churn_feature, x='feature_status', y='churn_rate_pct', color='feature_status',
        text='churn_rate_pct',
        labels={'feature_status': 'Usage of SSO Integration', 'churn_rate_pct': 'Churn Rate (%)'},
        title="Hypothesis Test Results: Impact of SSO on Churn"
    )
    fig_bar.update_traces(texttemplate='%{text}%', textposition='outside')
    st.plotly_chart(fig_bar)

st.markdown("---")

# VIZ 5: Time Series Trends (using the Date filter)
st.subheader("5. User Growth Trends Over Time")
fig_line = px.line(
    filtered_trends, x='date', y=['active_users', 'new_signups'],
    labels={'value': 'Users Count', 'date': 'Date', 'variable': 'Metric'},
    title="Daily Active Users & New Signups"
)
fig_line.update_layout(legend_title_text='Metrics')
st.plotly_chart(fig_line, use_container_width=True)

# ==========================================
# 5. RECOMMENDATIONS
# ==========================================
st.markdown("---")
st.header("Actionable Recommendations")
st.info("""
1. **Force or emphasize SSO Setup:** Users leveraging SSO churn at only 4.5% compared to 18.2%. Make this highly incentivized during the onboarding flow.
2. **Gamify Team Invites:** The Funnel chart reveals a severe drop from "First Project" (76% survival) down to "Invited Teammate" (24%). Introduce in-app prompts to explicitly bridge this gap.
3. **In-App AI Tours:** The scatter plot shows `ai_task_suggest` has the highest retention (92%), but moderate DAU compared to the Mobile App. Deploy a tooltip tour specifically for 'Casual Users' to introduce them down this high-retention path.
""")
