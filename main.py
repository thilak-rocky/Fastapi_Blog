from fastapi import FastAPI
from fastapi.responses import  HTMLResponse
app = FastAPI()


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

@app.get("/",response_class = HTMLResponse)
def home():
    return f"<h1>{posts[0]['title']}</h1>"
@app.get("/about")
def introduction():
    return  {"Message":"Welcome to my Blog! This is a simple FastAPI application that serves as a personal blog. Here, you can find various articles and posts about different topics. Stay tuned for more updates!"}
@app.get("/api/posts")
def get_posts():
    return posts