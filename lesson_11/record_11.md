# Day 11 — 30-11-2026

## Topics Learned
- FAISS IVF semantic search using real sentence embeddings instead of synthetic numerical vectors.
- Exact vs. approximate nearest-neighbor search.
- IVF training, centroids, quantizer, `nlist`, and `nprobe`.
- Recall@k and the latency–recall trade-off.
- Saving and loading FAISS indexes and original sentences using FAISS and NumPy.

## What I Understood
- The quantizer stores and searches cluster centroids, while the IVF inverted lists store document embeddings and their IDs.
- Increasing `nprobe` generally increases latency and improves recall.
- L2 normalization makes inner product equivalent to cosine similarity for unit vectors.
- Original sentence order must be preserved to maintain the mapping between vector IDs and text.
- A saved IVF index can be reused without retraining or regenerating document embeddings. Only new queries need to be embedded.
- My IVF and exact search results matched for the black hole query, achieving Recall@3 of 1.0.

## What I Struggled With
- Understanding the exact role of the quantizer during training, vector addition, and searching.
- Distinguishing cluster centroids from document embeddings.
- Identifying query and search-result array shapes, and iterating over them using `zip()`.

## Coding Exercises Completed
- **1/1:** Implemented an end-to-end FAISS IVF semantic search application using real sentences, including exact-search comparison, recall calculation, index persistence, and search using the restored index.

## Mock Interview Score
- **8.3/10** (mean of the six question scores: 8, 8.5, 8, 7, 9, 9.5).

## What I Need to Revise
- IVF search workflow.
- The role of the quantizer and centroids during training, addition, and searching.
- The relationship between `nlist`, `nprobe`, latency, and recall.

**Lesson status:** Completed.
