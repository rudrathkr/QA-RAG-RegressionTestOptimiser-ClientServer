import chromadb
import os
from sentence_transformers import SentenceTransformer
from synthetic_data import test_cases

model = SentenceTransformer("all-MiniLM-L6-v2")



BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")

client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(
    name="qa_test_cases",
    metadata={"hnsw:space": "cosine"}
)

for tc in test_cases:
    document = f"""
    Test Case ID: {tc['id']}
    Title: {tc['title']}
    Component: {tc['component']}
    Requirement: {tc['requirement']}
    Past Runs: {tc['past_runs']}
    Defects: {tc['defects']}
    Criticality: {tc['criticality']}
    """

    embedding = model.encode(document).tolist()

    collection.upsert(
        ids=[tc["id"]],
        documents=[document],
        embeddings=[embedding],
        metadatas=[{
            "test_case_id": tc["id"],
            "title": tc["title"],
            "component": tc["component"],
            "criticality": tc["criticality"],
            "past_failures": tc["past_runs"].count("fail"),
            "defect_count": len(tc["defects"])
        }]
    )

print("Data ingested successfully.")