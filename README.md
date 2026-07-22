# IndustrialMind AI

IndustrialMind AI is a Streamlit-based industrial knowledge intelligence app for maintenance, safety, and compliance workflows. It lets users upload documents, search them with RAG-style Q&A, run compliance checks, and generate a lightweight knowledge graph from facility content.

## Features

- **Knowledge Copilot** - Ask questions over uploaded industrial documents and get cited answers.
- **Compliance Checker** - Review document collections against industrial regulations and surface gaps, warnings, and compliant areas.
- **Knowledge Graph Explorer** - Extract entities and relationships from selected topics in your document set.
- **Sample Documents** - Load built-in demo documents for maintenance, confined space, and boiler safety scenarios.

## Tech Stack

- **Frontend:** Streamlit
- **LLM / reasoning:** Google Generative AI
- **Embeddings:** OpenAI embeddings (`text-embedding-3-small`)
- **Document parsing:** PyPDF2, python-docx

## Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the app

```bash
streamlit run app.py
```

### 3. Open the app

Visit:

```text
http://localhost:8501
```

### 4. Add your API key

Enter your API key in the sidebar. The app uses it for document embeddings and AI responses.

### 5. Load documents

You can either:

- click **Load Samples** to index the built-in industrial demo set, or
- upload your own `.txt`, `.pdf`, or `.docx` files and click **Process**

## Example Use Cases

- Find the maintenance schedule for a pump or boiler
- Check confined space safety requirements
- Review compliance gaps against Factory Act, OISD, PESO, or a custom standard
- Map relationships between equipment, procedures, hazards, and personnel

## Project Structure

```text
.
├── app.py
├── requirements.txt
└── utils/
    ├── ai_engine.py
    ├── document_processor.py
    └── sample_loader.py
```

## Notes

- The app keeps uploaded document text in memory for the current session.
- For best results, use documents with clear procedural or regulatory language.
- If you deploy this project, set the API key through your hosting platform's secret manager.

## Team Name NexERA
  - **Shivansh kaushik**
  - **Sameer Sahu**
  - **Anupam Dwivedi**
Shivansh kaushik
Sameer sahu
Anupam Dwivedi

## License

No license file is currently included in this repository.
