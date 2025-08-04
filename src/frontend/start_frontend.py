import subprocess
import sys
import os

def main():
    """Start the Streamlit frontend with auto-reload"""
    print("🚀 Starting Excel Agent Frontend with Auto-Reload...")
    print("📍 Make sure your FastAPI backend is running on http://localhost:8000")
    print("🌐 Frontend will be available at http://localhost:8501")
    print("🔄 Auto-reload is ENABLED - Frontend will reload when you save changes")
    print("-" * 60)
    
    # Change to the frontend directory
    frontend_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(frontend_dir)
    
    # Start Streamlit with auto-reload
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8501",
            "--server.address", "localhost",
            "--server.runOnSave", "true",
            "--server.fileWatcherType", "auto"
        ])
    except KeyboardInterrupt:
        print("\n👋 Frontend stopped by user")
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")

if __name__ == "__main__":
    main()
