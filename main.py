from fastapi import FastAPI
from fastapi.responses import HTMLResponse


app = FastAPI()


posts: list[dict] = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": "April 20, 2025",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": "April 21, 2025",
    },
]


@app.get("/", response_class=HTMLResponse, include_in_schema=False) # Browser access
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False) # stacking decorators to add mutiple endpoints for same page
def home():
    # return {"message": "Hey There Mister!!"}
    return f"<h1>{posts[0]['title']}</h1>"

""" include_in_schema=False ==> prevents the endpoint from 
showing up in the automatic API docs""" 


@app.get("/api/posts") # Programmatic access
def get_posts():
    return posts