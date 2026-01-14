# Main pipeline runner
import os
import csv

from data_loader import load_novels, load_test_cases
from chunking import chunk_novels
from retrieval import retrieve_relevant_chunks
from scoring import score_consistency


def main():
    PROJECT_ROOT = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )

    novels_dir = os.path.join(PROJECT_ROOT, "data", "novels")
    test_csv = os.path.join(PROJECT_ROOT, "data", "test.csv")
    results_path = os.path.join(PROJECT_ROOT, "results", "results.csv")

    print("Loading novels...")
    novels = load_novels(novels_dir)

    print("Loading test cases...")
    test_cases = load_test_cases(test_csv)

    print(f"Novels loaded: {len(novels)}")
    print(f"Test cases loaded: {len(test_cases)}")

    print("Chunking novels once...")
    all_chunks = chunk_novels(novels)

    os.makedirs(os.path.dirname(results_path), exist_ok=True)

    with open(results_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["story_id", "prediction", "rationale"])

        for case in test_cases:
            story_id = case["story_id"]
            novel_id = case["novel_id"]
            backstory = case["backstory"]

            if novel_id not in novels:
                writer.writerow([
                    story_id,
                    0,
                    "Referenced novel not found in dataset."
                ])
                continue

            novel_chunks = [
                c for c in all_chunks if c["novel_id"] == novel_id
            ]

            retrieved = retrieve_relevant_chunks(
                novel_chunks,
                backstory,
                top_k=5
            )

            prediction, rationale = score_consistency(retrieved)

            writer.writerow([story_id, prediction, rationale])

            print(f"Processed story_id={story_id}")

    print("✅ results.csv generated successfully")


if __name__ == "__main__":
    main()