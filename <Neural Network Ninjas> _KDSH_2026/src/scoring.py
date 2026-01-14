# Scores consistency vs contradiction
def score_consistency(retrieved_chunks):
    """
    Improved consistency scoring using:
    - Peak similarity
    - Average similarity
    - Evidence count
    - Evidence spread across the narrative
    """

    # No evidence at all
    if not retrieved_chunks:
        return 0, "No relevant narrative evidence found."

    similarities = [c["similarity"] for c in retrieved_chunks]

    max_sim = max(similarities)
    avg_sim = sum(similarities) / len(similarities)

    # Strong evidence threshold
    strong_chunks = [s for s in similarities if s >= 0.12]

    # Evidence spread (different chunk positions)
    unique_chunk_positions = len(
        set(c["chunk_id"] for c in retrieved_chunks)
    )

    # ---- Decision logic ----
    if max_sim >= 0.22:
        return 1, "Strong narrative evidence directly supports the backstory."

    if len(strong_chunks) >= 2 and avg_sim >= 0.12:
        return 1, "Multiple consistent narrative passages support the backstory."

    if len(strong_chunks) == 1 and unique_chunk_positions >= 3:
        return 1, "Narrative context broadly aligns with the backstory."

    return 0, "Backstory lacks sufficient supporting evidence in the narrative."


if __name__ == "__main__":
    # Quick sanity test
    dummy_chunks = [
        {"similarity": 0.35, "chunk_id": 12},
        {"similarity": 0.08, "chunk_id": 47},
        {"similarity": 0.15, "chunk_id": 89},
    ]

    prediction, rationale = score_consistency(dummy_chunks)
    print("Prediction:", prediction)
    print("Rationale:", rationale)