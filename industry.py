import streamlit as st
import plotly.express as px

def show_industry(df):

    st.title("🏢 Industry Analysis")

    industry = (
        df["Industry Vertical"]
        .dropna()
        .value_counts()
    )

    st.metric("🏢 Total Industries", len(industry))

    st.subheader("Top Industries")

    st.dataframe(
        industry.reset_index().rename(
            columns={
                "index": "Industry",
                "Industry Vertical": "Startup Count"
            }
        )
    )

    fig = px.pie(
        names=industry.index,
        values=industry.values,
        hole=0.45,
        title="Industry Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)