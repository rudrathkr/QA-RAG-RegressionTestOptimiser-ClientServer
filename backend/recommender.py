import chromadb
import os
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")



BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")

client = chromadb.PersistentClient(path=CHROMA_PATH)


collection = client.get_or_create_collection(
    name="qa_test_cases",
    metadata={"hnsw:space": "cosine"}
)

def normalize(value, max_value):
    if max_value == 0:
        return 0
    return value / max_value


def recommend_tests(new_story: str, top_k: int = 5):
    query_embedding = model.encode(new_story).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    recommendations = []

    for i in range(len(results["ids"][0])):
        metadata = results["metadatas"][0][i]
        document = results["documents"][0][i]
        distance = results["distances"][0][i]

        similarity_score = max(0, 1 - distance)
        failure_score = normalize(metadata["past_failures"], 4)
        defect_score = normalize(metadata["defect_count"], 3)
        criticality_score = normalize(metadata["criticality"], 5)

        final_score = (
            0.45 * similarity_score +
            0.25 * failure_score +
            0.20 * defect_score +
            0.10 * criticality_score
        )

        reason = (
            "Selected because it is semantically related to the new build change, "
            "has historical QA risk from past failures/defects, and has business criticality."
        )

        recommendations.append({
            "test_case_id": metadata["test_case_id"],
            "title": metadata["title"],
            "component": metadata["component"],
            "similarity_score": round(similarity_score, 2),
            "failure_score": round(failure_score, 2),
            "defect_score": round(defect_score, 2),
            "criticality_score": round(criticality_score, 2),
            "final_score": round(final_score, 2),
            "reason": reason,
            "context": document
        })

    recommendations.sort(key=lambda x: x["final_score"], reverse=True)
    return recommendations