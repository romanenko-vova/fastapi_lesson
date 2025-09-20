# pip install fastapi uvicorn python-multipart jinja2

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/calc", response_class=HTMLResponse)
async def calc(request: Request, a: str, b: str):
    c = int(a) + int(b)
    return templates.TemplateResponse(
        "calc.html", {"request": request, "c": c}
    )


@app.post("/calc_post")
async def calc_post(request: Request, a: str = Form(...), b: str = Form(...)):
    c = int(a) + int(b)
    return templates.TemplateResponse(
        "calc.html", {"request": request, "c": c}
    )
