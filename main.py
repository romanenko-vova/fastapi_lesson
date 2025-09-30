# pip install fastapi uvicorn python-multipart jinja2

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, validator, ValidationError
from typing import Union


templates = Jinja2Templates(directory="templates")


# pydantic model
class CalculationInput(BaseModel):
    a: Union[int, float]
    b: Union[int, float]
    operation: str

    @validator("operation")
    def validate_operation(cls, v):
        if v not in ["+", "-", "*", "/"]:
            raise ValueError("Неизвестная операция")
        return v


class CalculationOutput(BaseModel):
    c: Union[int, float] = 0
    a: Union[int, float] = 0
    b: Union[int, float] = 0
    operation: str = None
    error: Union[str, None] = None


app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


def calculate(a: int, b: int, operation: str):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b


@app.get("/calc", response_class=HTMLResponse)
async def calc(request: Request, a: str, operation: str, b: str):
    try:
        calc_input = CalculationInput(a=a, b=b, operation=operation)
        c = calculate(calc_input.a, calc_input.b, calc_input.operation)
        calc_output = CalculationOutput(
            a=calc_input.a, b=calc_input.b, operation=calc_input.operation, c=c
        )
        return templates.TemplateResponse(
            "calc.html", {"request": request, "calc_output": calc_output}
        )
    except ValidationError as e:
        calc_output = CalculationOutput(
            error="Брат, ты забыл, что такое числа?",
        )
        return templates.TemplateResponse(
            "calc.html",
            {"request": request, "calc_output": calc_output},
        )
    except Exception as e:
        calc_output = CalculationOutput(
            error="Что сильно не понятное",
        )
        return templates.TemplateResponse(
            "calc.html",
            {"request": request, "calc_output": calc_output},
        )


@app.post("/calc_post")
async def calc_post(request: Request, a: str = Form(...), b: str = Form(...)):
    c = int(a) + int(b)
    return templates.TemplateResponse(
        "calc.html", {"request": request, "c": c}
    )
