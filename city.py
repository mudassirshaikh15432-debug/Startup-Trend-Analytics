import streamlit as st
import plotly.express as px

def show_city(df):

    st.title("🏙️ City Analysis")

    city = (
        df["City  Location"]
        .dropna()
        .value_counts()
    )

    st.metric("🏙️ Total Cities", len(city))

    st.subheader("Top Startup Cities")

    st.dataframe(
        city.reset_index().rename(
            columns={
                "index": "City",
                "City  Location": "Startup Count"
            }
        )
    )

    fig2 = px.bar(
        x=city.values,
        y=city.index,
        orientation="h",
        color=city.values,
        text=city.values,
        title="🏙️ Top Cities"
    )

    fig2.update_layout(
        template="plotly_dark",
        title_x=0.5,
        height=500
    )

    fig2.update_traces(textposition="outside")

    st.plotly_chart(fig2, use_container_width=True)