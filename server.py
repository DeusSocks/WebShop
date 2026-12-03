from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from orm import ORM

app = FastAPI()
db = ORM()
templates = Jinja2Templates(directory="templates")

@app.get("/",response_class=HTMLResponse)
def main_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name = "index.html",
        context={"products": db.get_products()}
    )

#uvicorn server:app --reload