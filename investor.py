import streamlit as st
import plotly.express as px

def show_investor(df):

    st.title("💼 Investor Analysis")

    investors = (
        df["Investors Name"]
        .dropna()
        .value_counts()
        .head(15)
    )

    st.metric("💼 Unique Investors", df["Investors Name"].nunique())

    st.subheader("Top 15 Investors")

    st.dataframe(
        investors.reset_index().rename(
            columns={
                "index": "Investor",
                "Investors Name": "Investments"
            }
        )
    )

    fig = px.bar(
        df,
        x="Startup Name",
        y="Amount in USD",
        color="Amount in USD",
        text="Amount in USD",
        title="💰 Top Funded Startups"
    )

    fig.update_layout(
    template="plotly_dark",
    title_x=0.5
)

    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, use_container_width=True)