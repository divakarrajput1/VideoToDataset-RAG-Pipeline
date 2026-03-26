import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )


def search_similar(query_embedding, top_k=5):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT content, video, start_time
        FROM documents
        ORDER BY embedding <-> %s
        LIMIT %s;
    """, (str(query_embedding), top_k))

    results = cur.fetchall()

    cur.close()
    conn.close()

    return results