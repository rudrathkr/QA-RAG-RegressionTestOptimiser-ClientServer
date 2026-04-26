# QA Regression Test Optimizer

QA Regression Test Optimizer recommends regression test cases for a new build change or user story. It uses a FastAPI backend, local sentence-transformer embeddings, and ChromaDB vector search to find semantically similar historical test cases, then ranks them using similarity, past failures, defects, and criticality.

The React + Vite frontend lets a user enter a change description and select how many test cases to retrieve. The backend receives the request, queries the local vector database, applies scoring logic, and returns a ranked table of recommended regression tests.

<img width="1800" height="1320" alt="image" src="https://github.com/user-attachments/assets/682187a3-ec7d-4eae-a1ef-a86310dbb037" />



## Tools Used

| Tool | Purpose | Use |
| --- | --- | --- |
| Python | Backend language | API, RAG, scoring logic |
| FastAPI | Backend server | Exposes API endpoint for recommendations |
| Uvicorn | Server runner | Runs FastAPI locally |
| ChromaDB | Vector DB | Stores test case embeddings |
| sentence-transformers | Local embedding model | Converts stories/test cases into vectors |
| React | Frontend UI | User enters prompt and views result |
| Vite | React setup tool | Runs frontend locally |
| pandas | Optional | Data handling/reporting |
| Synthetic data | Demo QA data | Simulates test cases, results, defects |

## Prerequisites

Install these before starting the project setup:

1. Python 3.11 or later
2. Node.js 18 or later
3. npm, installed with Node.js
4. Git, if cloning this repository
5. A terminal or command prompt

Check installed versions:

```bash
python3 --version
node --version
npm --version
```

## Project Structure

```text
QA-RAG-Regression-ClientServer/
├── backend/
│   ├── main.py              # FastAPI app and API routes
│   ├── recommender.py       # RAG retrieval and scoring logic
│   ├── ingest.py            # Loads synthetic data into ChromaDB
│   ├── synthetic_data.py    # Demo QA test case data
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # React application
│   │   ├── App.css          # App styling
│   │   └── index.css        # Global styling
│   └── package.json         # Frontend dependencies and scripts
└── README.md
```

## Local Setup Steps

Follow these steps in order from the project root directory.

### 1. Open the Project Folder

```bash
cd /path/to/QA-RAG-Regression-ClientServer
```


### 2. Create a Python Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Backend Dependencies

```bash
pip install --upgrade pip
pip install -r backend/requirements.txt
```

### 5. Create or Refresh the Local Vector Database

Run the ingestion script once before starting the API. This reads the synthetic QA test cases, creates embeddings, and stores them in `backend/chroma_db`.

```bash
cd backend
python ingest.py
```

Expected output:

```text
Data ingested successfully.
```

### 6. Start the Backend API

Run this from the `backend` directory:

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Backend URLs:

```text
Health check: http://127.0.0.1:8000/
API docs:     http://127.0.0.1:8000/docs
Endpoint:     POST http://127.0.0.1:8000/recommend
```

Leave this terminal running.

### 7. Open a New Terminal for the Frontend

From the project root:

```bash
cd frontend
```

### 8. Install Frontend Dependencies

```bash
npm install
```

If you want to install exactly from `package-lock.json`, use:

```bash
npm ci
```

### 9. Start the Frontend

```bash
npm run dev
```

Open the frontend in a browser:

```text
http://127.0.0.1:5173/
```

### 10. Use the Application

1. Enter a build change or user story in the text area.
2. Select the number of test cases to recommend.
3. Click `Recommend Tests`.
4. View ranked regression test cases in the results table.

## API Request Example

You can test the backend directly with `curl`:

```bash
curl -X POST http://127.0.0.1:8000/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "story": "Password reset link expiry changed from 15 minutes to 10 minutes. User should not be able to use expired reset links.",
    "top_k": 5
  }'
```

## How the Recommendation Works

1. Synthetic QA test cases are converted into embeddings using `all-MiniLM-L6-v2`.
2. Embeddings and test metadata are stored in ChromaDB.
3. A new user story is converted into an embedding.
4. ChromaDB retrieves the most similar historical test cases.
5. The backend calculates a final score using:
   - semantic similarity
   - past failure count
   - defect count
   - business criticality
6. The frontend displays the ranked recommendations.

## Useful Commands

Run backend ingestion:

```bash
cd backend
python ingest.py
```

Run backend API:

```bash
cd backend
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Run frontend:

```bash
cd frontend
npm run dev
```

Build frontend:

```bash
cd frontend
npm run build
```

Lint frontend:

```bash
cd frontend
npm run lint
```

## Troubleshooting

### Backend API connection error

Make sure the backend is running on port `8000`:

```bash
curl http://127.0.0.1:8000/
```

### No recommendations returned

Run the ingestion script again:

```bash
cd backend
python ingest.py
```

### Frontend cannot connect to backend

Confirm the frontend is calling:

```text
http://127.0.0.1:8000/recommend
```

Also confirm the backend terminal does not show errors.

### First run is slow

The first backend run can take extra time because `sentence-transformers` downloads the `all-MiniLM-L6-v2` model locally.
