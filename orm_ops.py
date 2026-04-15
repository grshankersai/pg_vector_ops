from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Document
from sentence_transformers import SentenceTransformer

DB_URL = "postgresql+psycopg2://postgres:password@localhost:5432/vectordb"

engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)
session = Session()

model = SentenceTransformer("all-MiniLM-L6-v2")


### Create Operation

def create_doc(content):
    embedding = model.encode(content).tolist()
    doc = Document(content=content, embedding=embedding)

    session.add(doc)
    session.commit()


### Read:
def get_all_docs():
    return session.query(Document).all()


### Update
def update_doc(doc_id, new_content):
    doc = session.get(Document, doc_id)
    if doc:
        doc.content = new_content
        doc.embedding = model.encode(new_content).tolist()
        session.commit()

### Delete
def delete_doc(doc_id):
    doc = session.get(Document, doc_id)
    if doc:
        session.delete(doc)
        session.commit()


# create_doc("ORM makes database operations clean")




# delete_doc(12)
# update_doc(9,"Exercise regularly boosts cardiovascular  and muscular health")

# docs = get_all_docs()
# for d in docs:
#     print(d.id, d.content)



### Hybrid Search - 

from sqlalchemy import text

def hybrid_search(query_text, top_k=5):
    query_embedding = model.encode(query_text).tolist()

    query = text("""
        SELECT id, content,
        embedding <-> (:embedding)::vector AS vector_score,
        ts_rank(tsv, plainto_tsquery(:query_text)) AS keyword_score
        FROM documents
        ORDER BY vector_score ASC, keyword_score DESC
        LIMIT :top_k
    """)

    with engine.connect() as conn:
        results = conn.execute(query, {
            "embedding": query_embedding,
            "query_text": query_text,
            "top_k": top_k
        }).fetchall()

    return results


results = hybrid_search("AI database")

for r in results:
    print(r)