from itertools import starmap


def extract_entity(query, df):

    query = query.lower()

    # Industries
    industries = (
        df["Industry Vertical"]
        .dropna()
        .astype(str)
        .unique()
    )

    # Cities
    cities = (
        df["City  Location"]
        .dropna()
        .astype(str)
        .unique()
    )

    # Startup Names
    startups = (
        df["Startup Name"]
        .dropna()
        .astype(str)
        .unique()
    )

    industry = None
    city = None
    startup = None

    # Find Industry
    for item in industries:
        if item.lower() in query:
            industry = item
            break

    # Find City
    for item in cities:
        if item.lower() in query:
            city = item
            break

    # Find Startup
    for item in startups:
        if item.lower() in query:
            startup = item
            break

    return industry, city, startup