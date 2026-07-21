import streamlit as st
import plotly.express as px
import pandas as pd

def show_dashboard(df):

    st.title("📊 Startup Analytics Dashboard")

    # ===== Clean Funding Column =====
    data = df.copy()

    data["Amount in USD"] = (
        data["Amount in USD"]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("$", "", regex=False)
    )

    data["Amount in USD"] = pd.to_numeric(
        data["Amount in USD"],
        errors="coerce"
    ).fillna(0)

    # ===== KPI Cards =====
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🚀 Total Startups", len(df))

    with col2:
        st.metric("🏢 Industries", df["Industry Vertical"].nunique())

    with col3:
        st.metric("🏙️ Cities", df["City  Location"].nunique())

    with col4:
        st.metric(
            "💰 Total Funding",
            f"${data['Amount in USD'].sum():,.0f}"
        )

    st.divider()

    # ===== Sidebar Filters =====
    st.sidebar.header("🔍 Filters")

    industries = sorted(df["Industry Vertical"].dropna().unique())
    cities = sorted(df["City  Location"].dropna().unique())

    selected_industry = st.sidebar.selectbox(
        "Select Industry",
        ["All"] + industries
    )

    selected_city = st.sidebar.selectbox(
        "Select City",
        ["All"] + cities
    )

    filtered_df = df.copy()

    if selected_industry != "All":
        filtered_df = filtered_df[
            filtered_df["Industry Vertical"] == selected_industry
        ]

    if selected_city != "All":
        filtered_df = filtered_df[
            filtered_df["City  Location"] == selected_city
        ]

    st.subheader("Filtered Startups")
    st.dataframe(filtered_df)

    st.divider()

    # ===== Top Industries =====
    industry = filtered_df["Industry Vertical"].value_counts().head(10)
    fig = px.bar(
        x=industry.values,
        y=industry.index,
        orientation="h",
        color=industry.values,
        text=industry.values,
        title="🏭 Top 10 Industries"
    )

    fig.update_layout(
        template="plotly_dark",
        title_x=0.5,
        xaxis_title="Number of Startups",
        yaxis_title="Industry",
        height=500
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, use_container_width=True)

    # ===== Top Cities =====
    city = filtered_df["City  Location"].value_counts().head(10)

    fig2 = px.bar(
        x=city.index,
        y=city.values,
        title="Top Cities"
    )

    st.plotly_chart(fig2, use_container_width=True)