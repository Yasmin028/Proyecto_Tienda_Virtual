import subprocess
import sys
import os

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    print("Iniciando TRI TITAN NOVA en http://localhost:8000")
    print("Panel admin en http://localhost:8000/admin")
    print("Credenciales admin: admin@tritannova.com / admin123")
    subprocess.run([
        sys.executable, "-m", "uvicorn",
        "backend.main:app",
        "--reload",
        "--host", "0.0.0.0",
        "--port", "8000"
    ])
