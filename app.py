from config import VIDEOS
from ingestion.youtube_fetcher import fetch_transcript
from ingestion.transcript_cleaner import clean_transcript
from processing.chunker import semantic_chunk
from embeddings.embedder import embed_text
from db.pgvector_client import insert_chunk, get_conn
from retrieval.retriever import search_similar
from generation.qa_generator import generate_qa


def ingest_all():
    conn = get_conn()
    cur = conn.cursor()

    try:
        for title, video_id in VIDEOS:
            print(f"\n📥 Processing: {title}")

            transcript = fetch_transcript(video_id)
            cleaned = clean_transcript(transcript)
            chunks = semantic_chunk(cleaned)

            print(f"🧠 Total chunks: {len(chunks)}")

            for chunk in chunks:
                embedding = embed_text(chunk["text"])
                insert_chunk(cur, conn, chunk, embedding, title)

            print(f"✅ Finished: {title}")

        conn.commit()
        print("\n🎉 All videos processed and stored!")

    except Exception as e:
        conn.rollback()
        print(f"❌ Error during ingestion: {e}")

    finally:
        cur.close()
        conn.close()


def run_qa():
    print("\n🔍 Running QA Generation...")

    queries = [
        "how neural networks learn weights and biases",
        "attention mechanism in transformers explained",
        "what is deep learning and how it differs from machine learning",
        "practical explanation of machine learning concepts in Hindi",
    ]

    all_results = []

    for q in queries:
        emb = embed_text(q)
        results = search_similar(emb, top_k=3)
        all_results.extend(results)

    if not results:
        print("❌ No results found from retrieval.")
        return

    context = "\n".join([
        f"{r[0]} (Source: {r[1]} @ {round(r[2], 2)} sec)"
        for r in results
    ])

    output = generate_qa(context)

    print("\n📘 GENERATED QA DATASET:\n")
    print(output)


if __name__ == "__main__":
   # ingest_all()
    run_qa()