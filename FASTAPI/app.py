from fastapi import FastAPI
from routers.blog_get import router as get_router
from routers.blog_post import router as post_router



app = FastAPI()
app.include_router(get_router)
app.include_router(post_router)

@app.get("/hello")
def first_api():
    return {"message" : "Hello Pooja !"}
