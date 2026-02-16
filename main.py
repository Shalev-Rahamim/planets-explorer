import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from routers import pages_router, data_router
from dependencies import templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(pages_router)
app.include_router(data_router)

@app.exception_handler(404) 
async def custom_404_handler(request: Request, exc):
    return templates.TemplateResponse(
        "404.html", {"request": request}, status_code=404
    )


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
