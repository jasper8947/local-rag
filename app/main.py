from document_loader import split_documents
from embedding import embed_texts
from vector_store import VectorStore
from qa_chain import generate_answer_stream

# 讀檔
def load_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

documents = [
    {"text": load_file("data/sample.txt"), "source": "sample"},
    {"text": load_file("data/faq.txt"), "source": "faq"}
]

# chunk + metadata
chunks, sources = split_documents(documents)

# embedding
embeddings = embed_texts(chunks)

# vector DB
store = VectorStore(len(embeddings[0]))
store.add(embeddings, chunks, sources)

print("✅ RAG system ready (LOCAL, CPU)")

while True:
    query = input("\nAsk: ")
    q_emb = embed_texts([query])[0]

    results = store.search(q_emb, k=3)
    answer = generate_answer_stream(query, results)
    print("\n")