from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

intent_examples = {
    "highest_funding": [
        "Which startup has the highest funding?",
        "Who raised the most money?",
        "Highest funded startup",
        "Maximum funding"
    ],

    "lowest_funding": [
        "Which startup has the lowest funding?",
        "Least funded startup",
        "Minimum funding"
    ],

    "count_startups": [
        "How many startups are there?",
        "Number of startups",
        "Total startups"
    ],

    "top_investor": [
        "Top investor",
        "Most active investor",
        "Which investor invested the most?"
    ],

    "startup_details": [
        "Tell me about OYO",
        "Information about Paytm",
        "Details of Zomato"
    ]
}

intent_embeddings = {}

for intent, examples in intent_examples.items():
    intent_embeddings[intent] = model.encode(examples)


def detect_semantic_intent(query):

    query_embedding = model.encode([query])

    best_score = 0
    best_intent = "unknown"

    for intent, embeddings in intent_embeddings.items():

        score = cosine_similarity(
            query_embedding,
            embeddings
        ).max()

        if score > best_score:
            best_score = score
            best_intent = intent

    if best_score > 0.60:
        return best_intent

    return "unknown"