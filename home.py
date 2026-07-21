import streamlit as st

def show_home():

    st.title("🚀 Startup Trend Analytics")

    st.markdown("""
### 📊 Analyze Startup Funding with NLP & Data Analytics

This application helps analyze startup funding trends using
Natural Language Processing and interactive dashboards.

---

### 🚀 Features

✅ NLP Chatbot

✅ Startup Search

✅ Dashboard

✅ Funding Analysis

✅ Industry Analysis

✅ City Analysis

✅ Investor Analysis

✅ Year-wise Trends

✅ CSV Download
""")

    col1, col2 = st.columns(2)

    with col1:
        st.success("🤖 Ask questions using natural language.")

    with col2:
        st.info("📊 Explore analytics through interactive charts.")

    st.markdown("---")

    st.subheader("🛠️ Technologies Used")

    st.write("""
- Python
- Streamlit
- Pandas
- Plotly
- NLTK
- Scikit-learn
""")