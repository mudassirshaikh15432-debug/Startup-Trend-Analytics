from rapidfuzz import fuzz
from preprocess import preprocess_text

patterns = {
    "highest_funding": [
        "highest funding",
        "most funded startup",
        "maximum funding",
        "highest funded startup"
    ],

    "lowest_funding": [
        "lowest funding",
        "least funding",
        "minimum funding"
    ],

    "count_startups": [
        "how many startups",
        "number of startups",
        "total startups"
    ],

    "show_all": [
        "show all startups",
        "list all startups",
        "display all startups"
    ],

    "startup_info": [
        "tell me about startups",
        "about startups",
        "startup information"
    ],

    "top_funding": [
        "top funded startups",
        "top 10 funded startups",
        "highest funded startups"
    ],

    "top_investor": [
        "top investor",
        "most active investor",
        "which investor has invested the most"
    ],

    "list_investors": [
        "list all investors",
        "show investors",
        "all investors"
    ],

    "best_year": [
        "which year had the most funding",
        "best funding year",
        "highest funding year"
    ],

    "startup_investor": [
        "who invested in",
        "investor of",
        "invested in"
    ],

"startup_funding": [
    "funding of",
    "how much funding",
    "funding received"
],

"startup_details": [
    "tell me about",
    "information about",
    "details of"
]
}


def detect_intent(query):

    query = query.lower()

    best_intent = None
    best_score = 0

    for intent, examples in patterns.items():

        for example in examples:

            score = fuzz.partial_ratio(query, example)

            if score > best_score:

                best_score = score
                best_intent = intent

    if best_score >= 70:
        return best_intent

    return "unknown"