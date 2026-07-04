import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from database import Database
from config import Config
import os

app = FastAPI()

db = Database()

@app.on_event("startup")
async def startup_event():
    await db.initialize()

@app.get("/api/presence")
async def get_presence():
    return await db.get_all_presence()

@app.get("/api/games")
async def get_games():
    return await db.get_all_games()

# Mount the static files directory (frontend)
# We'll create this directory in the next step
STATIC_DIR = "web"
if os.path.exists(STATIC_DIR):
    app.mount(path="/static", mount_point=StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/")
async def read_index():
    return FileResponse("web/index.html")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=Config.PORT)
