from fastapi import FastAPI,Request,HTTPException,status
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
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

@app.get("/posts/{post_id}",include_in_schema=False)
def post_page(request:Request, post_id:int):
    for post in posts:
        if post.get("id") == post_id:
            title = post['title'][:50]
            return templates.TemplateResponse(
                request,
                "post.html",
                {"post":post,"title":title},
            )
    # return {"error": "Post not found"}  
    # -- This is not proper way to handle errors in FastAPI.Because it will give status code 200 even when the post is not found. 
    # Instead, we should raise an HTTPException.
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id {post_id} not found")


def introduction():
    return  {"Message":"Welcome to my Blog! This is a simple FastAPI application that serves as a personal blog. Here, you can find various articles and posts about different topics. Stay tuned for more updates!"}
@app.get("/api/posts")
def get_posts():
    return posts

@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "An error occurred. Please check your request and try again."
    )

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": exception.status_code,
            "title": exception.status_code,
            "message": message,
        },
        status_code=exception.status_code,
    )

@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exception.errors()},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "message": "Invalid request. Please check your input and try again.",
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
    )