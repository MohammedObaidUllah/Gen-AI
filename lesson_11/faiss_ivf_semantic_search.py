from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

sentences = [
    "Gravity causes spacetime to curve.",
    "Time passes differently near massive objects.",
    "Space and time are interconnected in the theory of relativity.",
    "Small changes in initial conditions can produce vastly different outcomes.",
    "The butterfly effect is associated with chaos theory.",
    "Chaotic systems can be deterministic yet difficult to predict.",
    "Empty space is not necessarily completely devoid of energy.",
    "Quantum fluctuations can occur even in a vacuum.",
    "The concept of absolute nothingness raises fundamental philosophical questions.",
    "Scientists search for signs of extraterrestrial life.",
    "Distant planets may contain conditions suitable for life.",
    "Intelligent alien civilizations remain an unconfirmed possibility."
]
nlist = 4
dimension = 384

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(sentences)
faiss.normalize_L2(embeddings)



exact_index = faiss.IndexFlatIP(embeddings.shape[1])

exact_index.add(embeddings)

print(exact_index.d)
print(exact_index.ntotal)

quantizer = faiss.IndexFlatIP(dimension)

ivf_index = faiss.IndexIVFFlat(
    quantizer,
    dimension,
    nlist,
    faiss.METRIC_INNER_PRODUCT
)

print("Before training:", ivf_index.is_trained)
ivf_index.train(embeddings)
print("After training:", ivf_index.is_trained)

print("Quantizer vectors:", quantizer.ntotal)
print("IVF vectors before adding:", ivf_index.ntotal)

ivf_index.add(embeddings)
print("IVF vectors after adding:", ivf_index.ntotal)

query = "What happens to time near a black hole?"
query_embed = model.encode([query])
faiss.normalize_L2(query_embed)

print("Exact Search Results: ")
exact_scores, exact_indices = exact_index.search(query_embed, k = 3)

for score, index in zip(exact_scores[0], exact_indices[0]):
    print(f"{index}: {sentences[index]}, similarity score: {score}")

ivf_index.nprobe = 2

print("IVF Search Results: ")
approx_scores, approx_indices = ivf_index.search(query_embed, k = 3)

for score, index in zip(approx_scores[0], approx_indices[0]):
    print(f"{index}: {sentences[index]}, similarity score: {score}")

exact_set = set(exact_indices[0])
approx_set = set(approx_indices[0])

common_set = exact_set.intersection(approx_set)

recall = len(common_set) / len(exact_set)
print("Recall@3: ", recall)


faiss.write_index(ivf_index, "lesson_11/ivf_index.faiss")
np.save("lesson_11/sentences.npy", sentences)
print("Index saved successfully!")