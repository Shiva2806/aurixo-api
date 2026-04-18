from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Aurixo API")

@app.get("/")
def read_root():
    return {"message": "Aurixo API is running on FastAPI"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
