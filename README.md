# Document Data Extraction Pipeline

This pipeline watches a folder for new documents (PDFs, images), detects document type and customer, extracts structured fields using LangChain with Gemini and OpenAI, and stores the results in PostgreSQL tables.

## Prerequisites

- Python 3.9+
- PostgreSQL running with tables created (see below)
- Google Gemini API key
- OpenAI API key

## Environment variables

Create a `.env` file or set:

```bash
GOOGLE_API_KEY=
OPENAI_API_KEY=
DATABASE_URL=
