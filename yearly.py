import streamlit as st
import pandas as pd
import plotly.express as px

def show_yearly(df):

    st.title("📅 Year-wise Funding Trends")

    data = df.copy()

    data["Date dd/mm/yyyy"] = pd.to_datetime(
        data["Date dd/mm/yyyy"],
        dayfirst=True,
        errors="coerce"
    )

    data["Year"] = data["Date dd/mm/yyyy"].dt.year
    # number of startups per year
    yearly_count = data.groupby("Year").size().reset_index(name="Startups")

    # total funding per year (ensure column exists and numeric)
    if "Amount in USD" in data.columns:
        data["Amount in USD"] = pd.to_numeric(data["Amount in USD"], errors="coerce").fillna(0)
        yearly_amount = data.groupby("Year")["Amount in USD"].sum().reset_index()
    else:
        yearly_amount = pd.DataFrame({"Year": yearly_count["Year"], "Amount in USD": 0})

    # merge for display
    yearly = yearly_count.merge(yearly_amount, on="Year")

    st.dataframe(yearly)

    fig = px.line(
        yearly,
        x="Year",
        y="Amount in USD",
        markers=True,
        title="📈 Funding Trend Over Years"
    )

    fig.update_layout(
        template="plotly_dark",
        title_x=0.5
    )

    st.plotly_chart(fig, use_container_width=True)