from fastapi import FastAPI
from routers.blog_get import router as get_router
from routers.blog_post import router as post_router
from db import models
from db.database import engine
from routers import user
from routers import article
from auth import authenticator
from fastapi import Request
from fastapi.responses import JSONResponse
from exception import StoryException
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

app.include_router(get_router)
app.include_router(post_router)
app.include_router(user.router)
app.include_router(article.router)
app.include_router(authenticator.router)


@app.get("/hello")
def first_api():
    return {"message" : "Hello Pooja !"}

@app.exception_handler(StoryException)
def Story_exception_handler(request:Request, exc: StoryException):
    return JSONResponse(
        {
            "status_code":418,
            "content":{"detail":exc.name}

        }
    )


models.Base.metadata.create_all(engine)

#CORS policy 

origins = [
    "https://frontendurl:port" #should come from env variable
    ]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ['*'],
    allow_headers = ['*']
    )
