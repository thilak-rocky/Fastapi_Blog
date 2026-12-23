from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
# from fastapi.responses import  HTMLResponse
app = FastAPI()
app.mount("/static",StaticFiles(directory="static"),name="static")
templates = Jinja2Templates(directory="templates")

posts: list[dict] = [
    {
        "id":1,
        "author":"Corey Schafer",
        "title":"FastAPI is awesome",
        "content":"This framework is really easy to use and super fast.",
        "date_posted":"April 20,2026",
    },
    {
        "id":2,
        "author":"John Doe",
        "title":"Learning FastAPI",
        "content":"I'm learning FastAPI and it's a great framework for building web applications.",
        "date_posted":"April 21,2026",
    },
]

@app.get("/",include_in_schema=False)
def home(request:Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts":posts,"title":"Home"},
        )
@app.get("/about")
def introduction():
    return  {"Message":"Welcome to my Blog! This is a simple FastAPI application that serves as a personal blog. Here, you can find various articles and posts about different topics. Stay tuned for more updates!"}
@app.get("/api/posts")
def get_posts():
    return posts