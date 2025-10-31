from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"email": "25f1000098@ds.study.iitm.ac.in", "message": "Hello from Codespaces!"}
