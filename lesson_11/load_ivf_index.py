from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

loaded_index = faiss.read_index("lesson_11/ivf_index.faiss")

sentences = np.load("lesson_11/sentences.npy")
print("Trained: ", loaded_index.is_trained)
print("Dimension: ", loaded_index.d)
print("Total vectors: ", loaded_index.ntotal)
print("Clusters: ", loaded_index.nlist)
print("nprobe: ", loaded_index.nprobe)


model = SentenceTransformer("all-MiniLM-L6-v2")

query = input("Enter a query: ")
query_embed = model.encode([query])

faiss.normalize_L2(query_embed)

approx_scores, approx_indices = loaded_index.search(query_embed, k = 3)

for score, index in zip(approx_scores[0], approx_indices[0]):
    print(f"{index}: {sentences[index]}, similarity score: {score}")