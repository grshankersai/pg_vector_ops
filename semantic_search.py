from sentence_transformers import SentenceTransformer
from sqlalchemy import create_engine, text

model = SentenceTransformer("all-MiniLM-L6-v2")

DB_URL = "postgresql+psycopg2://postgres:password@localhost:5432/vectordb"
engine = create_engine(DB_URL)

def semantic_search(query_text, top_k=5):
    query_embedding = model.encode(query_text).tolist()

    query = text("""
        SELECT id, content,
        embedding <-> (:query_embedding)::vector AS distance
        FROM documents
        ORDER BY embedding <-> (:query_embedding)::vector
        LIMIT :top_k
    """)

    with engine.connect() as conn:
        results = conn.execute(query, {
            "query_embedding": query_embedding,
            "top_k": top_k
        }).fetchall()

    return results


results = semantic_search("Technology")

for r in results:
    print(r)