from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

def semantic_chunk(transcript, threshold=0.75):
    chunks = []
    current_chunk = []
    
    prev_embedding = None

    for t in transcript:
        text = t["text"]
        emb = model.encode(text)

        if prev_embedding is not None:
            similarity = np.dot(prev_embedding, emb) / (
                np.linalg.norm(prev_embedding) * np.linalg.norm(emb)
            )

            if similarity < threshold:
                chunks.append(current_chunk)
                current_chunk = []

        current_chunk.append(t)
        prev_embedding = emb

    if current_chunk:
        chunks.append(current_chunk)

    final_chunks = []
    for i, chunk in enumerate(chunks):
        final_chunks.append({
            "text": " ".join([c["text"] for c in chunk]),
            "start": chunk[0]["start"],
            "end": chunk[-1]["start"],
            "chunk_index": i
        })

    return final_chunks