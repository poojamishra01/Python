from fastapi import FastAPI
from routers.blog_get import router as get_router
from routers.blog_post import router as post_router
from db import models
from db.database import engine
from routers import user
from routers import article



app = FastAPI()

app.include_router(get_router)
app.include_router(post_router)
app.include_router(user.router)
app.include_router(article.router)


@app.get("/hello")
def first_api():
    return {"message" : "Hello Pooja !"}

models.Base.metadata.create_all(engine)