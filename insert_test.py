from sqlalchemy import create_engine, text
from sentence_transformers import SentenceTransformer

# DB connection
DB_URL = "postgresql+psycopg2://postgres:password@localhost:5432/vectordb"
engine = create_engine(DB_URL)

# Load embedding model (384 dim)
model = SentenceTransformer("all-MiniLM-L6-v2")

def insert_document(content):
    embedding = model.encode(content).tolist()

    query = text("""
        INSERT INTO documents (content, embedding)
        VALUES (:content, :embedding)
    """)

    with engine.connect() as conn:
        conn.execute(query, {
            "content": content,
            "embedding": embedding
        })
        conn.commit()

# Test insert
insert_document("Machine learning algorithms improve with more data")
insert_document("Climate change affects global weather patterns")
insert_document("Healthy eating includes plenty of vegetables and fruits")
insert_document("Space exploration has advanced with reusable rockets")
insert_document("Renewable energy sources reduce carbon emissions")
insert_document("Music therapy can help with mental health")
insert_document("Blockchain technology enables secure transactions")
insert_document("Exercise regularly boosts cardiovascular health")
insert_document("Virtual reality creates immersive gaming experiences")
insert_document("Sustainable farming practices preserve soil quality")