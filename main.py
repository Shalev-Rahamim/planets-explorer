import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routers import pages_router, data_router

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(pages_router)
app.include_router(data_router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
