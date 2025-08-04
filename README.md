# How to Run the Project

## Backend (FastAPI)

1. Open a terminal in the project root directory.
2. Run the following command to start the backend server:

```bash
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

- The backend will be available at: http://localhost:8000

## Frontend (Streamlit)

1. Open a new terminal window.
2. Run the following command to start the frontend:

```bash
python src/frontend/start_frontend.py
```

- The frontend will be available at: http://localhost:8501

---

Make sure the backend is running before starting the frontend.

# How to Run the Project (using uv)

## Initialize uv

1. In the project root directory, run:

```bash
uv init
```

---

## Backend (FastAPI)

1. Start the backend server with:

```bash
uv run main.py
```

- The backend will be available at: http://localhost:8000

## Frontend (Streamlit)

1. Start the frontend with:

```bash
uv run src/frontend/start_frontend.py
```

- The frontend will be available at: http://localhost:8501

---

Make sure the backend is running before starting the frontend.