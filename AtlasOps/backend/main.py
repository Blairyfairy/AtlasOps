from fastapi import FastAPI
app=FastAPI(title="AtlasOps")
@app.get("/")
def root():
    return {"name":"AtlasOps","status":"online"}
