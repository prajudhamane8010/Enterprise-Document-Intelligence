from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def build_search_index(chunks):
    """Create a TF-IDF search index from document chunks."""
    texts = [chunk["text"] for chunk in chunks]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(texts)
    return {"vectorizer": vectorizer, "matrix": matrix}

def search_chunks(question, index, chunks, top_k=4):
    """Return the most relevant document chunks for a question."""
    query_vector = index["vectorizer"].transform([question])
    scores = cosine_similarity(query_vector, index["matrix"]).flatten()
    best_indices = scores.argsort()[::-1][:top_k]
    results = []
    for idx in best_indices:
        if scores[idx] > 0:
            result = dict(chunks[idx])
            result["score"] = float(scores[idx])
            results.append(result)
    return results
