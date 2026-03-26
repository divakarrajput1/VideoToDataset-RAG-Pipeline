# Video to Dataset: RAG-based Pipeline
I built a Retrieval-Augmented Generation (RAG) pipeline that processes YouTube videos on neural networks and deep learning to generate 5 high-quality QA pairs.

# Tech Stack 
```
Python
SentenceTransformers
PostgreSQL + PGVector (Docker)
Groq LLM
youtube-transcript-api
```
# Approach 
I approached the problem in two phases: 
first, I ingested the transcripts by splitting them into topic-wise chunks, converting those chunks into embeddings, and storing them in a vector database. 
Second, I generated a QA dataset by retrieving relevant chunks and using an LLM to produce grounded answers.

# Flow
I used Python along with youtube-transcript-api to extract transcripts, applied semantic chunking and generated embeddings using SentenceTransformers (all-MiniLM-L6-v2).

These embeddings were stored in PostgreSQL with PGVector (running on Docker) and I implemented vector similarity search for retrieval.

Finally, I used the Groq API (LLaMA model) to generate grounded question-answer pairs with proper source attribution.

# Pipeline Flow
```
YouTube → Transcript → Chunking → Embeddings → PGVector → Retrieval → LLM → QA Output
```
