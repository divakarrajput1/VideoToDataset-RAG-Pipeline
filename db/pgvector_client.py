import psycopg2
from config import DB_CONFIG


def get_conn():
    return psycopg2.connect(**DB_CONFIG)


def insert_chunk(cur, conn, chunk, embedding, video_title):
    try:
        embedding_str = str(embedding)

        cur.execute("""
            INSERT INTO documents 
            (content, embedding, video, start_time, end_time, chunk_index)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            chunk["text"],
            embedding_str,
            video_title,
            chunk["start"],
            chunk["end"],
            chunk["chunk_index"]
        ))

    except Exception as e:
        conn.rollback()  # 🔥 VERY IMPORTANT
        print(f"❌ Error inserting chunk: {e}")