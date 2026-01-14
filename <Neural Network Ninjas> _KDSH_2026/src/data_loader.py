# Loads novel and backstory text files
import os
import csv
import re


def normalize_name(name: str) -> str:
    """
    Normalize book names to match filenames.
    """
    name = name.lower()
    name = re.sub(r"[^a-z0-9\s]", "", name)
    name = name.replace(" ", "_")
    return name


def load_text_files(folder_path):
    texts = {}

    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_id = os.path.splitext(filename)[0]
            normalized_id = normalize_name(file_id)

            file_path = os.path.join(folder_path, filename)
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                texts[normalized_id] = f.read()

    return texts


def load_novels(novels_dir):
    return load_text_files(novels_dir)


def load_test_cases(csv_path):
    """
    Uses actual test.csv columns:
    id, book_name, content
    """
    test_cases = []

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            test_cases.append({
                "story_id": row["id"],
                "novel_id": normalize_name(row["book_name"]),
                "backstory": row["content"]
            })

    return test_cases


if __name__ == "__main__":
    PROJECT_ROOT = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )

    novels_dir = os.path.join(PROJECT_ROOT, "data", "novels")
    test_csv = os.path.join(PROJECT_ROOT, "data", "test.csv")

    novels = load_novels(novels_dir)
    test_cases = load_test_cases(test_csv)

    print(f"Loaded {len(novels)} novels")
    print(f"Loaded {len(test_cases)} test cases")
    print("Sample test case:", test_cases[0])