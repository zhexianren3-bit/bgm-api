from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "短视频BGM API"}
@app.get("/list")
def list(category: str = "热门"):
    return {"success": True, "bgm": [{"name": "BGM1", "url": "https://example.com/bgm1.mp3"}]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
