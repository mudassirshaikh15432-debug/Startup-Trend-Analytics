def search_by_industry(df, industry):

    result = df[
        df["Industry Vertical"]
        .str.contains(industry, case=False, na=False)
    ]

    return result[
        ["Startup Name", "Industry Vertical", "City  Location"]
    ]
def search_by_city(df, city):

    return df[
        df["City  Location"].str.contains(city, case=False, na=False)
    ]


def search(df, industry=None, city=None):

    result = df.copy()

    if industry:
        result = result[
            result["Industry Vertical"]
            .str.contains(industry, case=False, na=False)
        ]

    if city:
        result = result[
            result["City  Location"]
            .str.contains(city, case=False, na=False)
        ]

    return result


def search_startup(df, startup):

    return df[
        df["Startup Name"]
        .str.contains(startup, case=False, na=False)
    ]