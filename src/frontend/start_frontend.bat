@echo off
echo Starting Excel Agent Frontend with Auto-Reload...
echo.
echo Make sure your FastAPI backend is running on http://localhost:8000
echo.
echo Auto-reload is ENABLED - Frontend will reload when you save changes
echo.
cd /d "%~dp0"
streamlit run app.py --server.port 8501 --server.address localhost --server.runOnSave true --server.fileWatcherType auto
