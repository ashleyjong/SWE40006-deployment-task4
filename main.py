from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "User": "Ashley Jong",
        "Unit": "SWE40006 - Software Deployment",
        "Level": "Distinction Task",
        "Message": "FastAPI Web Server successfully deployed via Docker!"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "container_running": True}