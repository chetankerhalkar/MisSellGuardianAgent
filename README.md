# MisSellGuardianAgent

A multi-agent workflow for sales compliance analysis using LangGraph (Python) and React (TypeScript).
This application ingests sales transcripts, checks for mandatory disclosures and forbidden patterns using an LLM, scores the risk, and provides coaching feedback.

## Prerequisites

- Python 3.10+
- Node.js 18+

## Backend Setup

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # Windows (PowerShell)
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables:**
    Create a `.env` file in the `backend/` directory with the following content:
    ```env
    OPENAI_API_KEY=sk-your-openai-api-key
    OPENAI_MODEL=gpt-4o-mini
    ```

5.  **Run the Server:**
    ```bash
    uvicorn app.main:app --reload
    ```
    - API URL: `http://localhost:8000`
    - Swagger Docs: `http://localhost:8000/docs`

## Frontend Setup

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

2.  **Install dependencies:**
    ```bash
    npm install
    # Additional libraries used
    npm install axios
    npm install -D tailwindcss postcss autoprefixer
    npx tailwindcss init -p
    ```

3.  **Run the Development Server:**
    ```bash
    npm run dev
    ```
    - App URL: `http://localhost:5173`

## Architecture

- **Backend**: FastAPI + LangGraph.
    - `app/graph/`: Contains the agent workflow nodes (ingestion, rules, analysis, coaching).
    - `app/models.py`: Domain models.
    - `analysis.db`: SQLite database for storing results.
- **Frontend**: React + Vite + TypeScript.

## Usage Guide

1.  Start the Backend (`uvicorn app.main:app --reload`).
2.  Start the Frontend (`npm run dev`).
3.  Go to `http://localhost:5173`.
4.  Use the **New Analysis** page to submit a transcript.
5.  View the list of analyses on the **Dashboard**.
