# NimbusAI Data Analyst Assessment: Product Usage & Feature Adoption

Welcome to my submission for the **NimbusAI Data Analyst Intern  Challenge**. This repository contains a comprehensive data analysis pipeline focused on **Option B: Product Usage & Feature Adoption**.

The goal of this project is to analyze product telemetry and billing data, extract meaningful insights across both relational (PostgreSQL) and NoSQL (MongoDB) databases, and present actionable recommendations to product leadership via an interactive dashboard.

---

## 📂 Repository Structure

```text
.
├── Data_Analyst_Assignment_Brief.pdf  # Original prompt and requirements
├── README.md                          # Project documentation
├── dashboard_app.py                   # Task 4: Streamlit Interactive Dashboard
├── nimbus_core.sql                    # Raw Data: PostgreSQL database dump (Billing/Customers)
├── nimbus_events.js                   # Raw Data: MongoDB database dump (Product Events)
├── presentation_guide.md              # Task 5: Script/Guide for the video walkthrough
├── requirements.txt                   # Python dependencies for the dashboard
├── task_1_sql_queries.sql             # Task 1: Advanced SQL queries
├── task_2_mongo_queries.js            # Task 2: MongoDB aggregation pipelines
└── task_3_analysis.py                 # Task 3: Python data wrangling and statistical analysis
```

---

## 🛠️ Tasks Breakdown

### Task 1: SQL Data Extraction (`task_1_sql_queries.sql`)
Answers complex business questions using PostgreSQL:
- **Joins & Aggregations:** Calculates active customers, MRR, and support ticket rates per plan tier.
- **Window Functions:** Ranks customers by lifetime value (LTV) within their tiers.
- **CTEs & Subqueries:** Identifies high-risk downgrades correlated with support ticket volume.
- **Time Series:** Computes MoM growth rates and rolling 3-month churn rates safely.
- **Advanced Logic:** Detects duplicate customer accounts using email domains and overlapping team members.

### Task 2: NoSQL Event Analysis (`task_2_mongo_queries.js`)
Builds advanced aggregation pipelines in MongoDB to analyze user behavior:
- **Session Metrics:** Calculates average weekly sessions and duration percentiles.
- **Feature Retention:** Computes Daily Active Users (DAU) and 7-day retention rates per product feature.
- **Funnel Analysis:** Tracks user onboarding drop-offs from Signup → Login → Workspace → Project → Teammate Invite.
- **Engagement Scoring:** Identifies top-engaged Free Tier users as potential upsell targets.

### Task 3: Data Wrangling & Statistics (`task_3_analysis.py`)
Bridges the gap between the relational and document databases using `pandas` and `scipy`:
- **Wrangling:** Cleans mismatched IDs, standardizes timezones to UTC, handles missing values, and merges SQL customer data with MongoDB event logs.
- **Hypothesis Testing:** Performs a Chi-Square test of independence to validate if using the `sso_integration` feature significantly reduces churn (spoiler: it does!).
- **Segmentation:** Creates a rule-based behavioral segmentation model splitting users into Power Users, Core Users, Casual Users, and At-Risk based on event volume and feature breadth.

### Task 4: Interactive Dashboard (`dashboard_app.py`)
A polished, stakeholder-ready Streamlit application that tells a cohesive story combining all data sources.
- **5 Custom Visualizations:** Includes a cross-database chart proving the SSO/Churn hypothesis.
- **Dynamic Filtering:** Slice data by Plan Tier, Customer Segment, and Date Range.
- **Actionable Takeaways:** Ends with 3 specific, data-backed recommendations for the VP of Product.

### Task 5: Presentation (`presentation_guide.md`)
The script and structural guide used for the 5-minute video walkthrough (Loom) presenting the findings to leadership.

---

## 🚀 Setup & Installation

To run the analysis scripts or the interactive dashboard locally, you will need Python 3.8+ installed.

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ra399/nimbusai-analysis.git
   cd nimbusai-analysis
   ```

2. **Install the required Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Interactive Dashboard:**
   ```bash
   python -m streamlit run dashboard_app.py
   ```
   *The dashboard will automatically open in your default browser at `http://localhost:8501`.*

---

## 💡 Key Actionable Recommendations

Based on the cross-database analysis, here are the top 3 recommendations for the Product and Customer Success teams:
1. **Incentivize SSO Setup:** Customers leveraging SSO churn at only **4.5% compared to 18.2%**. Make this highly incentivized during the onboarding flow.
2. **Gamify Team Invites:** The funnel data reveals a massive drop after a user creates their first project. Introduce in-app prompts or credits to explicitly bridge the gap to inviting teammates.
3. **In-App AI Tours:** AI features exhibit massive retention (92%) but have moderate DAU. Deploy a tooltip tour specifically targeting 'Casual Users' to guide them to this high-retention feature.


