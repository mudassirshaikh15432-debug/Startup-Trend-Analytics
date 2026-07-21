import streamlit as st
import pandas as pd
import plotly.express as px

def show_funding(df):

    st.title("💰 Funding Analysis")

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

    st.metric(
        "💵 Total Funding",
        f"${data['Amount in USD'].sum():,.0f}"
    )

    top = (
        data.sort_values(
            "Amount in USD",
            ascending=False
        )
        .head(10)
    )

    st.subheader("Top 10 Funded Startups")

    st.dataframe(
        top[
            [
                "Startup Name",
                "Amount in USD",
                "Industry Vertical"
            ]
        ]
    )

    fig = px.bar(
        top,
        x="Startup Name",
        y="Amount in USD",
        title="Top 10 Funded Startups"
    )

    st.plotly_chart(fig, use_container_width=True)