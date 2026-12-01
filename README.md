# 📊 Executive Retail Sales BI Dashboard

An interactive Business Intelligence (BI) dashboard built with **Python**, **Streamlit**, and **Plotly** to analyze retail sales performance, customer demographics, and revenue trends.

## 🔗 Live Interactive Dashboard
👉 **[View Live Dashboard on Streamlit Community Cloud](YOUR_STREAMLIT_LINK_HERE)**  
*(Will be updated immediately after deployment)*

---

## 📸 Dashboard Preview
### 1. Executive KPIs & Automated Insights
![Dashboard KPIs](dashboard_kpis.png)

### 2. Interactive Visual Analytics
![Dashboard Charts](dashboard_charts.png)

---

## ✨ Key Features
- **Dynamic Filtering:** Slice data by Product Category, Customer Gender, Age Group, and Date Range with graceful empty-state handling.
- **Executive KPI Cards:** Real-time tracking of Total Revenue, Total Transactions, Average Order Value (AOV), and Units Sold with dynamic delta comparisons.
- **Automated Executive Insights:** Context-aware summary callout highlighting top-performing categories and peak sales months.
- **Interactive Plotly Visuals:** Monthly revenue trends, category share breakdown, category-by-gender comparisons, and age-vs-spending scatter analysis with OLS trendlines.
- **Data Export:** One-click CSV download for filtered datasets.

---

## 💡 3 Actionable Business Recommendations
1. **Prioritize Electronics Inventory & Marketing:** Electronics generates the highest share of revenue (~34.4%, $156,905) with strong average transaction values. Allocating extra promotional budget and ensuring zero stockouts in Electronics—especially during peak months like May—will maximize top-line growth.
2. **Implement Bundle Pricing in Beauty & Clothing:** While Beauty and Clothing drive steady transaction volume, their average order value trails Electronics. Introducing bundle offers (e.g., "Buy 2, Get 15% Off") or loyalty cross-sells can lift basket size and overall AOV.
3. **Tailor Campaigns by Age & Gender Segments:** Spending remains consistent across adult age brackets (26–50), with strong female participation in Beauty and Clothing and balanced male spending in Electronics. Targeted digital ads segmented by category preference will improve marketing ROI.

---

## 🛠️ Tech Stack & Local Setup
- **Frontend/App:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Visualization & Stats:** Plotly Express, Statsmodels

To run locally:
```bash
git clone [https://github.com/nadawia57-dot/executive-bi-dashboard.git](https://github.com/nadawia57-dot/executive-bi-dashboard.git)
cd executive-bi-dashboard
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py