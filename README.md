# Infinite MCP: Local Development Setup

This guide explains how to set up a local Postgres vector database using Docker, create a Python virtual environment, and run `mcp_conn.py` to populate the database with MCP tool embeddings.

---

## 1. Start Postgres with pgvector (Docker)

1. Start the database container:

```sh
docker-compose up -d
```

## 2. Set Up Python Virtual Environment

1. In your project directory, create a virtual environment:

```sh
python -m venv venv
```

2. Activate the virtual environment:

- **Command Prompt:**
  ```sh
  venv\Scripts\activate
  ```
- **PowerShell:**
  ```sh
  .\venv\Scripts\Activate
  ```

3. Install dependencies:

```sh
pip install -r requirements.txt
```

---

## 3. Add Your OpenAI API Key

Before running the embedding pipeline, create a `.env` file in the project root with your OpenAI API key:

```
OPENAI_API_KEY=sk-...
```

## 4. Run the Embedding Pipeline

Run the following command to generate embeddings for MCP Tools and populate the Postgres database:

```sh
python mcp_conn.py
```

- This will:
  - Discover tools from all MCP servers
  - Generate OpenAI embeddings for each tool
  - Insert the tool name, description, and embedding vector into the `tool_embeddings` table in Postgres

---


