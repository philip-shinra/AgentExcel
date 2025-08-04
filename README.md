
# How to Run the Project (using uv)
# Add the api keys in the .env files follow .env.example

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