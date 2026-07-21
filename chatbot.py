import pandas as pd
from semantic_intent import detect_semantic_intent

def chatbot(query, df):

    query = query.lower()

    # ================= Greetings =================
    if query in ["hi", "hello", "hey", "good morning", "good evening"]:
        return (
            "👋 Hello! Welcome to Startup Trend Analytics Chatbot.\n\n"
            "You can ask me:\n"
            "• Which startup has the highest funding?\n"
            "• How many startups are there?\n"
            "• Top industries\n"
            "• Top cities\n"
            "• Top investors\n"
            "• Total funding"
        )

    intent = detect_semantic_intent(query)

    # ================= Highest Funding =================
    if intent == "highest_funding":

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

        highest = data.loc[data["Amount in USD"].idxmax()]

        return f"""
🏢 Startup : {highest['Startup Name']}
💰 Funding : ${highest['Amount in USD']:,.0f}
🏭 Industry : {highest['Industry Vertical']}
📍 City : {highest['City  Location']}
"""

    # ================= Total Startups =================
    elif intent == "count_startups":
        return f"📊 Total startups in dataset: {len(df)}"

    # ================= Top Industries =================
    elif "top industries" in query:

        industries = (
            df["Industry Vertical"]
            .dropna()
            .value_counts()
            .head(5)
        )

        return "🏭 Top Industries:\n\n" + industries.to_string()

    # ================= Top Cities =================
    elif "top cities" in query:

        cities = (
            df["City  Location"]
            .dropna()
            .value_counts()
            .head(5)
        )

        return "🏙️ Top Cities:\n\n" + cities.to_string()

    # ================= Top Investors =================
    elif "top investors" in query:

        investors = (
            df["Investors Name"]
            .dropna()
            .value_counts()
            .head(5)
        )

        return "💼 Top Investors:\n\n" + investors.to_string()


    # ================= Total Funding =================
    elif "total funding" in query:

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

        total = data["Amount in USD"].sum()

        return f"💰 Total Funding Raised: ${total:,.0f}"
    
    # ================= Lowest Funding =================
    elif intent == "lowest_funding":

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

        lowest = data.loc[data["Amount in USD"].idxmin()]

        return f"""
🏢 Startup : {lowest['Startup Name']}
💰 Funding : ${lowest['Amount in USD']:,.0f}
🏭 Industry : {lowest['Industry Vertical']}
📍 City : {lowest['City  Location']}
"""

    # ================= Show All Startups =================
    elif intent == "show_all":

        startups = df["Startup Name"].dropna().tolist()

        return "🚀 Startups:\n\n" + "\n".join(startups[:50])

    # ================= Startup Information =================
    elif intent == "startup_info":

        return (
            f"There are {len(df)} startups in the dataset.\n\n"
            "The dataset contains:\n"
            "• Startup Name\n"
            "• Industry\n"
            "• City\n"
            "• Funding Amount\n"
            "• Investors"
        )

    # ================= Top 10 Funded Startups =================
    elif intent == "top_funding":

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

        top = data.sort_values(
            "Amount in USD",
            ascending=False
        ).head(10)

        return top[["Startup Name", "Amount in USD"]].to_string(index=False)

    # ================= Most Active Investor =================
    elif intent == "top_investor":

        investor = (
            df["Investors Name"]
            .dropna()
            .value_counts()
            .idxmax()
        )

        return f"🏆 Most Active Investor: {investor}"

    # ================= List Investors =================
    elif intent == "list_investors":

        investors = (
            df["Investors Name"]
            .dropna()
            .unique()
        )

        return "\n".join(investors[:50])

    # ================= Best Funding Year =================
    elif intent == "best_year":

        data = df.copy()

        data["Date"] = pd.to_datetime(
            data["Date"],
            errors="coerce"
        )

        data["Year"] = data["Date"].dt.year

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

        year = (
            data.groupby("Year")["Amount in USD"]
            .sum()
            .idxmax()
        )

        return f"📈 Highest funding was received in {year}."
    elif intent == "startup_details":

     startup = None

    for s in df["Startup Name"].dropna().unique():

        if s.lower() in query:

            startup = s
            break

    if startup:

        row = df[
            df["Startup Name"] == startup
        ].iloc[0]

        return f"""
🏢 Startup : {row['Startup Name']}
🏭 Industry : {row['Industry Vertical']}
📍 City : {row['City  Location']}
💰 Funding : {row['Amount in USD']}
💼 Investor : {row['Investors Name']}
"""
    elif intent == "startup_investor":

     startup = None

    for s in df["Startup Name"].dropna().unique():

        if s.lower() in query:

            startup = s
            break

    if startup:

        investor = df.loc[
            df["Startup Name"] == startup,
            "Investors Name"
        ].values[0]

        return f"💼 {startup} was funded by {investor}."
    elif intent == "startup_funding":

     startup = None

    for s in df["Startup Name"].dropna().unique():

        if s.lower() in query:

            startup = s
            break

    if startup:

        funding = df.loc[
            df["Startup Name"] == startup,
            "Amount in USD"
        ].values[0]

        return f"💰 {startup} received funding of ${funding}."
    
    # ================= Default =================
    else:
        return "❌ Sorry, I don't understand that question."