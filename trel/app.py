from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Trellis3D is alive!"}
