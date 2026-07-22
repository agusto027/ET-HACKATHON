import json
import google.generativeai as genai
from utils.document_processor import retrieve_relevant_chunks


def ask_question(question: str, vector_store: dict, api_key: str) -> str:
    genai.configure(api_key=api_key)
    context_chunks = retrieve_relevant_chunks(question, vector_store, api_key, top_k=4)
    context_str = "\n\n".join([f"[Source: {c['source']}]\n{c['text']}" for c in context_chunks])

    prompt = f"""You are an expert Industrial Safety & Compliance AI Assistant.
Answer the user's question accurately using ONLY the provided document context below.
If the context doesn't contain the answer, use your industrial engineering knowledge but explicitly state it wasn't in the uploaded docs.
Always cite your sources ([Source: filename]) at the end of relevant statements.

CONTEXT FROM UPLOADED DOCUMENTS:
{context_str}

USER QUESTION:
{question}"""

    try:
        model = genai.GenerativeModel("gemini-3.5-flash")
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error communicating with Gemini API: {e}"


def check_compliance(regulation: str, vector_store: dict, api_key: str) -> dict:
    genai.configure(api_key=api_key)
    all_text = "\n\n".join([c["text"] for c in vector_store.get("chunks", [])])

    prompt = f"""You are an elite Industrial Safety Inspector. Audit the following company procedural text against the regulatory standard: "{regulation}".

You MUST respond with a strictly valid JSON object and nothing else. No markdown, no code blocks, just raw JSON:
{{
    "score": <integer from 0 to 100>,
    "items": [
        {{"requirement": "clause description", "status": "pass", "finding": "what was found"}},
        {{"requirement": "clause description", "status": "fail", "finding": "what is missing"}},
        {{"requirement": "clause description", "status": "warn", "finding": "what needs attention"}}
    ],
    "summary": "Executive summary of compliance status and top recommendations."
}}

Generate exactly 8-10 items. Status must be only: pass, fail, or warn.

PROCEDURAL TEXT TO AUDIT:
{all_text[:6000]}"""

    try:
        model = genai.GenerativeModel("gemini-3.5-flash")
        response = model.generate_content(prompt)
        raw = response.text.strip()
        if raw.startswith("```"):
            parts = raw.split("```")
            raw = parts[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()
        return json.loads(raw)
    except Exception as e:
        return {
            "score": 0,
            "items": [{"requirement": "Error", "status": "fail", "finding": f"Audit failed: {str(e)}"}],
            "summary": "Compliance check encountered an error. Please try again."
        }


def extract_knowledge_graph(topic: str, vector_store: dict, api_key: str) -> dict:
    genai.configure(api_key=api_key)
    all_text = "\n\n".join([c["text"] for c in vector_store.get("chunks", [])[:5]])

    prompt = f"""Analyze this industrial text related to '{topic}' and extract key entities and their relationships.
Respond ONLY with raw valid JSON, no markdown, no code blocks:
{{
    "nodes": ["Entity1", "Entity2", "Entity3"],
    "edges": [
        {{"source": "Entity1", "relation": "relationship_type", "target": "Entity2"}}
    ],
    "categories": {{
        "Entity1": "Equipment",
        "Entity2": "Procedure"
    }},
    "summary": "Brief description of this knowledge network."
}}

Valid category values: Equipment, Procedure, Regulation, Hazard, Personnel, Chemical, Document
Extract 8-12 nodes and 8-12 edges focused on '{topic}'.

TEXT:
{all_text[:5000]}"""

    try:
        model = genai.GenerativeModel("gemini-3.5-flash")
        response = model.generate_content(prompt)
        raw = response.text.strip()
        if raw.startswith("```"):
            parts = raw.split("```")
            raw = parts[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()
        return json.loads(raw)
    except Exception:
        return {
            "nodes": [topic],
            "edges": [],
            "categories": {topic: "Equipment"},
            "summary": "Graph generation failed. Please try again."
        }