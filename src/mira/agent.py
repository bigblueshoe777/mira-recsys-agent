from .retrieval import load_catalog, retrieve
from .ranking import rank

def recommend(preferences: dict):
    cat = load_catalog()
    cand = retrieve(cat, genre=preferences.get('genre'), year_min=preferences.get('year_min'))
    ranked = rank(cand, boost_recent=True)
    return ranked.head(preferences.get('k', 3))
