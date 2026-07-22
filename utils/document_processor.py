import io
from typing import Dict, List
from openai import OpenAI


def process_documents(uploaded_files) -> Dict[str, str]:
    """Extract text from uploaded files (TXT, PDF, DOCX)."""
    doc_texts = {}
    for file in uploaded_files:
        name = file.name
        content = ""
        if name.endswith(".txt"):
            content = file.read().decode("utf-8", errors="ignore")
        elif name.endswith(".pdf"):
            try:
                import PyPDF2
                reader = PyPDF2.PdfReader(io.BytesIO(file.read()))
                for page in reader.pages:
                    content += page.extract_text() + "\n"
            except Exception as e:
                content = f"[PDF extraction error: {e}]"
        elif name.endswith(".docx"):
            try:
                import docx
                doc = docx.Document(io.BytesIO(file.read()))
                content = "\n".join([para.text for para in doc.paragraphs])
            except Exception as e:
                content = f"[DOCX extraction error: {e}]"

        if content.strip():
            doc_texts[name] = content
    return doc_texts


def chunk_text(text: str, chunk_size: int = 600, overlap: int = 100) -> List[str]:
    """Split text into manageable overlapping chunks."""
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = " ".join(words[i: i + chunk_size])
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks


def get_vector_store(doc_texts: Dict[str, str], api_key: str):
    """Generates vector embeddings using OpenAI API."""
    client = OpenAI(api_key=api_key)
    all_chunks = []
    embeddings_list = []

    for doc_name, text in doc_texts.items():
        chunks = chunk_text(text)
        for chunk in chunks:
            if len(chunk.strip()) < 30:
                continue
            all_chunks.append({"text": chunk, "source": doc_name})

    if not all_chunks:
        return {"chunks": [], "embeddings": [], "client": client}

    for chunk_data in all_chunks:
        try:
            response = client.embeddings.create(
                model="text-embedding-3-small",
                input=chunk_data["text"]
            )
            embeddings_list.append(response.data[0].embedding)
        except Exception as e:
            print(f"Embedding error: {e}")
            embeddings_list.append([0.0] * 1536)

    return {
        "chunks": all_chunks,
        "embeddings": embeddings_list,
        "client": client
    }


def retrieve_relevant_chunks(query: str, vector_store: dict, api_key: str, top_k: int = 4) -> List[dict]:
    """Vector search using cosine similarity on OpenAI embeddings."""
    if not vector_store or not vector_store.get("embeddings"):
        return []

    client = vector_store.get("client") or OpenAI(api_key=api_key)

    try:
        query_resp = client.embeddings.create(
            model="text-embedding-3-small",
            input=query
        )
        query_vector = query_resp.data[0].embedding
    except Exception:
        return vector_store["chunks"][:top_k]

    scored_chunks = []
    for idx, doc_vector in enumerate(vector_store["embeddings"]):
        score = sum(q * d for q, d in zip(query_vector, doc_vector))
        scored_chunks.append((score, vector_store["chunks"][idx]))

    scored_chunks.sort(key=lambda x: x[0], reverse=True)

    return [
        {"text": chunk["text"], "source": chunk["source"]}
        for score, chunk in scored_chunks[:top_k]
    ]