import requests
import json

def generate_answer(query, retrieved_docs):
    context = "\n".join([doc["text"] for doc in retrieved_docs])

    sources = list(set([doc["source"] for doc in retrieved_docs]))

    prompt = f"""
You are an AI assistant.

Answer the question based only on the context below.

Context:
{context}

Question:
{query}

Also mention the source (e.g., sample or faq) in your answer.
"""

    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )

    return res.json()["response"], sources

def generate_answer_stream(query, retrieved_docs):
    context = "\n".join([d["text"] for d in retrieved_docs])

    prompt = f"""
    
Answer ONLY from context. If not found say 'not found'.

Context:
{context}

Question:
{query}
"""
    
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": True
        },
        stream=True
    )

    full_response = ""

    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            token = data.get("response", "")
            print(token, end="", flush=True)
            full_response += token

    return full_response

