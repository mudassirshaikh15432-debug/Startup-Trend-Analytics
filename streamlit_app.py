import streamlit as st
from preprocess import load_and_clean_data
from chatbot import chatbot
from dashboard import show_dashboard
from entity_extractor import extract_entity
from analytics import search, search_startup
from funding import show_funding
from industry import show_industry
from city import show_city
from investor import show_investor
from yearly import show_yearly
from home import show_home


# Load dataset
df = load_and_clean_data()


# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

st.set_page_config(
    page_title="Startup Trend Analytics",
    page_icon="🚀",
    layout="wide"
)
st.sidebar.title("🚀 Startup Analytics")
st.sidebar.markdown("---")
st.sidebar.write("### Navigation")


menu = st.sidebar.selectbox(
    "📋 Navigation",
    [
        "🏠 Home",
        "💬 Chatbot",
        "📊 Dashboard",
        "💰 Funding Analysis",
        "🏢 Industry Analysis",
        "🏙️ City Analysis",
        "💼 Investor Analysis",
        "📅 Year-wise Trends"
    ]
)

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()
# ---------------- Dashboard ---------------- #

if menu == "🏠 Home":

    show_home()

elif menu == "📊 Dashboard":

    show_dashboard(df)

elif menu == "💰 Funding Analysis":

    show_funding(df)

elif menu == "🏢 Industry Analysis":

    show_industry(df)

elif menu == "🏙️ City Analysis":

    show_city(df)

elif menu == "💼 Investor Analysis":

    show_investor(df)

elif menu == "📅 Year-wise Trends":

    show_yearly(df)

elif menu == "💬 Chatbot":

    st.title("🤖 Startup Trend Analytics Chatbot")

    # Display previous messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Ask anything about startups...")

    if prompt:

        # Save user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        # Extract entities
        industry, city, startup = extract_entity(prompt, df)

        # Search by Startup Name
        if startup:

            result = search_startup(df, startup)

            with st.chat_message("assistant"):

                if result.empty:

                    reply = "No startup found."

                    st.warning(reply)

                else:

                    reply = f"Found information for {startup}."

                    st.success(reply)

                    st.dataframe(result)

        # Search by Industry or City
        elif industry or city:

            result = search(df, industry, city)

            with st.chat_message("assistant"):

                if result.empty:

                    reply = "No startups found."

                    st.warning(reply)

                else:

                    reply = f"Found {len(result)} startup(s)."

                    st.success(reply)

                    st.dataframe(result)

                    csv = result.to_csv(index=False).encode("utf-8")

                    st.download_button(
                        "📥 Download CSV",
                        csv,
                        "startup_results.csv",
                        "text/csv"
                    )

        # Chatbot response
        else:

            reply = chatbot(prompt, df)

            with st.chat_message("assistant"):
                st.markdown(reply)

        # Save assistant message
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": reply
            }
        )