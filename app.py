import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. إعدادات الصفحة الأساسية
st.set_page_config(
    page_title="Executive Retail BI Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. تنسيق CSS
st.markdown("""
<style>
    /* خلفية الصفحة الرئيسية */
    .stApp {
        background-color: #F3F8FD;
    }
    
    /* تنسيق القائمة الجانبية */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #D0E1F2;
    }

    /* (KPI Cards) */
    .kpi-card {
        background: #FFFFFF;
        border-radius: 18px;
        padding: 18px 20px;
        box-shadow: 0 4px 20px rgba(34, 58, 94, 0.06);
        border: 1px solid #D0E1F2;
        margin-bottom: 12px;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(34, 58, 94, 0.10);
    }
    .kpi-top {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 10px;
    }
    .kpi-icon {
        width: 42px;
        height: 42px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        flex-shrink: 0;
    }
    .icon-navy { background: #E3ECF7; color: #223A5E; }
    .icon-steel { background: #E8F1FA; color: #355982; }
    .icon-sky { background: #EDF5FC; color: #4D79A8; }
    .icon-ice { background: #F3F8FD; color: #6E9ECC; border: 1px solid #D0E1F2; }

    .kpi-title {
        font-size: 0.85rem;
        color: #4D79A8;
        font-weight: 700;
        margin: 0;
    }
    .kpi-value {
        font-size: 1.65rem;
        font-weight: 800;
        color: #223A5E;
        margin: 2px 0 6px 0;
        line-height: 1.2;
    }
    .kpi-delta {
        font-size: 0.78rem;
        font-weight: 700;
        display: inline-block;
        padding: 3px 9px;
        border-radius: 999px;
    }
    .delta-pos { background: #E6F4EA; color: #137333; }
    .delta-neg { background: #FCE8E6; color: #C5221F; }

    /* حاويات الرسوم البيانية البيضاء */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border-radius: 20px !important;
        border: 1px solid #D0E1F2 !important;
        box-shadow: 0 4px 22px rgba(34, 58, 94, 0.05) !important;
        padding: 16px !important;
    }

    /* مربع الاستنتاج الذكي */
    .insight-banner {
        background: linear-gradient(135deg, #E8F1FA 0%, #D0E1F2 100%);
        border: 1px solid #9FC0E3;
        border-radius: 16px;
        padding: 16px 20px;
        color: #223A5E;
        font-size: 0.92rem;
        line-height: 1.5;
    }

    /* زر التحميل */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #223A5E 0%, #355982 100%) !important;
        color: #F3F8FD !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        padding: 0.6rem 1rem !important;
        box-shadow: 0 4px 14px rgba(34, 58, 94, 0.25) !important;
    }
    .stDownloadButton > button:hover {
        background: linear-gradient(135deg, #355982 0%, #4D79A8 100%) !important;
    }

    @media (max-width: 640px) {
        .kpi-value { font-size: 1.4rem; }
        .kpi-card { padding: 14px 16px; }
    }
</style>
""", unsafe_allow_html=True)

# 3. تحميل البيانات بمسار نسبي + @st.cache_data
@st.cache_data
def load_data():
    df = pd.read_csv("data/retail_sales.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    bins = [17, 25, 35, 50, 100]
    labels = ["18-25 (Gen Z)", "26-35 (Young Adults)", "36-50 (Adults)", "50+ (Seniors)"]
    df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels)
    return df

df = load_data()

# 4. (Sidebar Filters)
st.sidebar.markdown("### 🎛️ Dashboard Filters")
st.sidebar.caption("Filter data dynamically across all charts")

categories = st.sidebar.multiselect(
    "Product Category",
    options=sorted(df["Product Category"].unique()),
    default=sorted(df["Product Category"].unique())
)

genders = st.sidebar.multiselect(
    "Customer Gender",
    options=sorted(df["Gender"].unique()),
    default=sorted(df["Gender"].unique())
)

age_groups = st.sidebar.multiselect(
    "Age Group",
    options=df["Age Group"].cat.categories.tolist(),
    default=df["Age Group"].cat.categories.tolist()
)

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()
date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered_df = df[
    (df["Product Category"].isin(categories)) &
    (df["Gender"].isin(genders)) &
    (df["Age Group"].isin(age_groups)) &
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
]

# ترويسة الصفحة العلوية
st.markdown(f"""
<div style="margin-bottom: 16px;">
    <span style="font-size: 0.82rem; color: #355982; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em;">
        📊 Business Intelligence &amp; Analytics
    </span>
    <h1 style="margin: 2px 0 4px 0; font-size: clamp(1.6rem, 3vw, 2.3rem); color: #223A5E; font-weight: 800;">
        Executive Retail Dashboard
    </h1>
    <p style="margin: 0; color: #4D79A8; font-size: 0.92rem;">
        Track sales performance, customer demographics, and category revenue — all in one place.
    </p>
</div>
""", unsafe_allow_html=True)

# 5. (Empty-State Handling)
if filtered_df.empty:
    st.warning("⚠️ No data matches your selected filters. Open the sidebar (top-left arrow) and adjust your selection.")
    st.stop()

# 6. (KPIs + Deltas)
total_revenue = filtered_df["Total Amount"].sum()
total_orders = filtered_df["Transaction ID"].nunique()
avg_order_value = filtered_df["Total Amount"].mean()
total_units = filtered_df["Quantity"].sum()

revenue_share = (total_revenue / df["Total Amount"].sum()) * 100
orders_share = (total_orders / df["Transaction ID"].nunique()) * 100

overall_aov = df["Total Amount"].mean()
aov_delta = ((avg_order_value - overall_aov) / overall_aov) * 100

overall_units = df["Quantity"].mean()
units_delta = ((filtered_df["Quantity"].mean() - overall_units) / overall_units) * 100

# عرض الـ 4 بطاقات في مربعات بيضاء مستقلة
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">
            <div class="kpi-icon icon-navy">💰</div>
            <p class="kpi-title">Total Revenue</p>
        </div>
        <div class="kpi-value">${total_revenue:,.0f}</div>
        <span class="kpi-delta delta-pos">↑ {revenue_share:.1f}% of total sales</span>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">
            <div class="kpi-icon icon-steel">🛍️</div>
            <p class="kpi-title">Transactions</p>
        </div>
        <div class="kpi-value">{total_orders:,}</div>
        <span class="kpi-delta delta-pos">↑ {orders_share:.1f}% of all orders</span>
    </div>
    """, unsafe_allow_html=True)

with c3:
    aov_class = "delta-pos" if aov_delta >= 0 else "delta-neg"
    aov_arrow = "↑" if aov_delta >= 0 else "↓"
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">
            <div class="kpi-icon icon-sky">💳</div>
            <p class="kpi-title">Avg Order Value</p>
        </div>
        <div class="kpi-value">${avg_order_value:,.2f}</div>
        <span class="kpi-delta {aov_class}">{aov_arrow} {abs(aov_delta):.1f}% vs overall avg</span>
    </div>
    """, unsafe_allow_html=True)

with c4:
    unit_class = "delta-pos" if units_delta >= 0 else "delta-neg"
    unit_arrow = "↑" if units_delta >= 0 else "↓"
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">
            <div class="kpi-icon icon-ice">📦</div>
            <p class="kpi-title">Units Sold</p>
        </div>
        <div class="kpi-value">{total_units:,}</div>
        <span class="kpi-delta {unit_class}">{unit_arrow} {abs(units_delta):.1f}% basket size</span>
    </div>
    """, unsafe_allow_html=True)

# 7. الاستنتاج الذكي التلقائي + زر التحميل
top_category = filtered_df.groupby("Product Category")["Total Amount"].sum().idxmax()
top_cat_rev = filtered_df.groupby("Product Category")["Total Amount"].sum().max()
top_month = filtered_df.groupby("Month")["Total Amount"].sum().idxmax()

ins_col, btn_col = st.columns([3.2, 1])
with ins_col:
    st.markdown(f"""
    <div class="insight-banner">
        💡 <strong>Automated Executive Insight:</strong> <b>{top_category}</b> leads performance with 
        <b>${top_cat_rev:,.0f}</b> ({(top_cat_rev/total_revenue)*100:.1f}% of selected revenue), peaking in <b>{top_month}</b>.
    </div>
    """, unsafe_allow_html=True)

with btn_col:
    st.write("")
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Export Filtered CSV",
        data=csv_data,
        file_name="retail_sales_filtered.csv",
        mime="text/csv",
        use_container_width=True
    )

st.write("")

# 8. Plotly 
mobile_safe_config = {
    "responsive": True,
    "displayModeBar": False,
    "scrollZoom": False
}
contrast_palette = ["#223A5E", "#0D9488", "#F59E0B"]

# الصف الأول من الرسوم: Trend + Donut Breakdown
row1_col1, row1_col2 = st.columns([1.6, 1])

with row1_col1:
    with st.container(border=True):
        st.markdown("<span style='color:#223A5E; font-weight:700;'>📈 Revenue Performance Over Time</span>", unsafe_allow_html=True)
        st.caption("Monthly sales trend segmented by product category")
        monthly_trend = filtered_df.groupby(["Month", "Product Category"], as_index=False)["Total Amount"].sum()
        fig_trend = px.line(
            monthly_trend,
            x="Month",
            y="Total Amount",
            color="Product Category",
            markers=True,
            color_discrete_sequence=contrast_palette
        )
        fig_trend.update_traces(line=dict(width=3), marker=dict(size=7))
        fig_trend.update_layout(
            height=320,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#223A5E"),
            dragmode=False,
            hovermode="x unified",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, title=None),
            margin=dict(l=5, r=5, t=35, b=5),
            xaxis=dict(fixedrange=True, showgrid=False, title=None),
            yaxis=dict(fixedrange=True, gridcolor="#E6EFF8", title=None)
        )
        st.plotly_chart(fig_trend, use_container_width=True, config=mobile_safe_config)

with row1_col2:
    with st.container(border=True):
        st.markdown("<span style='color:#223A5E; font-weight:700;'>🍩 Revenue Share by Category</span>", unsafe_allow_html=True)
        st.caption("Proportional contribution to total sales")
        cat_share = filtered_df.groupby("Product Category", as_index=False)["Total Amount"].sum()
        fig_donut = px.pie(
            cat_share,
            names="Product Category",
            values="Total Amount",
            hole=0.62,
            color_discrete_sequence=contrast_palette
        )
        fig_donut.update_traces(textposition="inside", textinfo="percent", textfont_color="#FFFFFF")
        fig_donut.update_layout(
            height=320,
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#223A5E"),
            dragmode=False,
            legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5, title=None),
            margin=dict(l=5, r=5, t=20, b=35),
            annotations=[dict(text=f"${total_revenue/1000:.0f}K", x=0.5, y=0.5, font_size=18, font_color="#223A5E", font_weight="bold", showarrow=False)]
        )
        st.plotly_chart(fig_donut, use_container_width=True, config=mobile_safe_config)

# الصف الثاني من الرسوم: Comparison + Relationship
row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    with st.container(border=True):
        st.markdown("<span style='color:#223A5E; font-weight:700;'>📊 Category Comparison by Gender</span>", unsafe_allow_html=True)
        st.caption("Total spending across male & female segments")
        cat_gender = filtered_df.groupby(["Product Category", "Gender"], as_index=False)["Total Amount"].sum()
        fig_comp = px.bar(
            cat_gender,
            x="Product Category",
            y="Total Amount",
            color="Gender",
            barmode="group",
            text_auto=".2s",
            color_discrete_map={"Male": "#223A5E", "Female": "#E11D48"}
        )
        fig_comp.update_traces(marker_line_width=0, cliponaxis=False)
        fig_comp.update_layout(
            height=320,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#223A5E"),
            dragmode=False,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, title=None),
            margin=dict(l=5, r=5, t=35, b=5),
            xaxis=dict(fixedrange=True, showgrid=False, title=None),
            yaxis=dict(fixedrange=True, gridcolor="#E6EFF8", title=None)
        )
        st.plotly_chart(fig_comp, use_container_width=True, config=mobile_safe_config)

with row2_col2:
    with st.container(border=True):
        st.markdown("<span style='color:#223A5E; font-weight:700;'>🎯 Customer Age vs. Spending (OLS Trend)</span>", unsafe_allow_html=True)
        st.caption("Transaction distribution & regression trendline")
        fig_rel = px.scatter(
            filtered_df,
            x="Age",
            y="Total Amount",
            color="Product Category",
            size="Quantity",
            size_max=11,
            trendline="ols",
            opacity=0.75,
            color_discrete_sequence=contrast_palette
        )
        fig_rel.update_layout(
            height=320,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#223A5E"),
            dragmode=False,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, title=None),
            margin=dict(l=5, r=5, t=35, b=5),
            xaxis=dict(fixedrange=True, showgrid=False, title="Customer Age"),
            yaxis=dict(fixedrange=True, gridcolor="#E6EFF8", title="Amount ($)")
        )
        st.plotly_chart(fig_rel, use_container_width=True, config=mobile_safe_config)

# جدول البيانات في الأسفل
with st.container(border=True):
    st.markdown("<span style='color:#223A5E; font-weight:700;'>📋 Recent Filtered Transactions</span>", unsafe_allow_html=True)
    st.dataframe(
        filtered_df[["Transaction ID", "Date", "Gender", "Age", "Product Category", "Quantity", "Total Amount"]]
        .sort_values(by="Date", ascending=False),
        use_container_width=True,
        hide_index=True
    )