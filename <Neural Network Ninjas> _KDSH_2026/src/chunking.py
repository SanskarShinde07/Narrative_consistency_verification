# Splits long novels into overlapping chunks
import re


def clean_text(text: str) -> str:
    """
    Clean raw text by normalizing whitespace.
    """
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100):
    """
    Split text into overlapping word-based chunks.

    Args:
        text (str): Full document text
        chunk_size (int): Number of words per chunk
        overlap (int): Number of overlapping words between chunks

    Returns:
        list[str]: List of chunk strings
    """
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]
        chunk = " ".join(chunk_words)
        chunks.append(chunk)

        # move window forward with overlap
        start += chunk_size - overlap

    return chunks


def chunk_novels(novels: dict, chunk_size: int = 500, overlap: int = 100):
    """
    Chunk all novels and attach metadata.

    Args:
        novels (dict): {novel_id: novel_text}

    Returns:
        list[dict]: Each dict has novel_id, chunk_id, text
    """
    all_chunks = []

    for novel_id, text in novels.items():
        cleaned = clean_text(text)
        chunks = chunk_text(cleaned, chunk_size, overlap)

        for idx, chunk in enumerate(chunks):
            all_chunks.append({
                "novel_id": novel_id,
                "chunk_id": idx,
                "text": chunk
            })

    return all_chunks


if __name__ == "__main__":
    # quick sanity test
    sample = "This is a test sentence. " * 300
    chunks = chunk_text(sample)

    print(f"Generated {len(chunks)} chunks")
    print("First chunk preview:")
    print(chunks[0][:200])