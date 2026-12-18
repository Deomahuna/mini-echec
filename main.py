import sys; print("Demarrage du service..."); sys.exit(1)
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "DeployAI test"}
  
