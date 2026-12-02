# Lesson 12 — Model Evaluation and Text Generation
**Date:** 01-12-2026, 02-12-2026

## 1. Topics Learned
- Tokenization and tokenizers.
- RoBERTa, BART, DistilBART and GPT-2.
- Encoder-only, decoder-only and encoder-decoder architectures.
- Difference between top-k in sentiment classification and text generation.
- Temperature, top-k and top-p sampling.
- Beam search and generation length parameters.
- Quantitative and qualitative model evaluation.
- Hallucination, faithfulness, coherence, relevance, diversity, repetition and information retention.
- Class imbalance and limitations of accuracy.

## 2. What I Understood
- Higher classification accuracy does not necessarily indicate better model performance.
- Small evaluation datasets cannot reliably establish generalization.
- How tokenizers convert text into tokens.
- How different model architectures are suitable for different NLP tasks.
- How `num_beams`, `min_length` and `max_new_tokens` influence generation.
- How extreme sampling parameter values affect text generation quality.
- The trade-off between diversity and coherence.
- Deterministic decoding does not eliminate hallucinations.
- Evaluation criteria should depend on application requirements.

## 3. What I Struggled With
- Explaining temperature, top-k and top-p precisely.
- Differentiating minimum and maximum generation length constraints.
- Recalling model architectures.
- Explaining technical concepts concisely during interviews.

## 4. Coding Exercises Completed
- Sentiment classification evaluation using two datasets.
- Debugging incorrect accuracy calculations.
- BART summarization evaluation across four configurations, producing 12 summaries.
- GPT-2 generation experiments producing 20 continuations.
- Qualitative evaluation of generated outputs.

## 5. Mock Interview Score
**8.4/10 (42/50)**

## 6. What I Need to Revise
- Temperature, top-k and top-p sampling.
- Encoder-only, decoder-only and encoder-decoder architectures.
- Minimum and maximum generation length parameters.
- Model evaluation metrics.
- Technical communication and concise interview answers.