
def split_into_chunks(text, chunk_size=120, overlap=25):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


if __name__ == "__main__":
    sample = "This is a sample document for testing text chunking."
    print(split_into_chunks(sample, chunk_size=5, overlap=1))
