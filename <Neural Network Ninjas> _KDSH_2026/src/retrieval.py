# Retrieves relevant chunks for a backstory
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def retrieve_relevant_chunks(chunks, backstory_text, top_k=5):
    """
    Retrieve most relevant novel chunks for a given backstory.

    Args:
        chunks (list[dict]): Output of chunk_novels()
                             Each dict has keys: novel_id, chunk_id, text
        backstory_text (str): Hypothetical backstory text
        top_k (int): Number of top chunks to retrieve

    Returns:
        list[dict]: Top-k relevant chunks with similarity scores
    """
    # Extract text only
    chunk_texts = [c["text"] for c in chunks]

    # Combine backstory + chunks for TF-IDF
    documents = [backstory_text] + chunk_texts

    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=5000
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    # Compute cosine similarity between backstory and each chunk
    similarities = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    )[0]

    # Attach similarity score to chunks
    scored_chunks = []
    for idx, score in enumerate(similarities):
        scored_chunk = chunks[idx].copy()
        scored_chunk["similarity"] = float(score)
        scored_chunks.append(scored_chunk)

    # Sort by similarity (descending)
    scored_chunks.sort(key=lambda x: x["similarity"], reverse=True)

    return scored_chunks[:top_k]


if __name__ == "__main__":
    # simple sanity test
    dummy_chunks = [
        {"novel_id": "n1", "chunk_id": 0, "text": "He was born in poverty and struggled early in life."},
        {"novel_id": "n1", "chunk_id": 1, "text": "Later in the story, he became wealthy and powerful."},
        {"novel_id": "n2", "chunk_id": 0, "text": "The weather was calm and the sea was quiet."}
    ]

    backstory = "The character experienced poverty during childhood."

    results = retrieve_relevant_chunks(dummy_chunks, backstory, top_k=2)

    for r in results:
        print(r["novel_id"], r["chunk_id"], r["similarity"])