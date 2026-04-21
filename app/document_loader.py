from langchain.text_splitter import RecursiveCharacterTextSplitter

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    all_chunks = []
    metadata = []

    for doc in documents:
        chunks = splitter.split_text(doc["text"])
        all_chunks.extend(chunks)
        metadata.extend([doc["source"]] * len(chunks))

    return all_chunks, metadata