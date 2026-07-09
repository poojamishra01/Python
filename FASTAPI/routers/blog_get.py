from fastapi import APIRouter, status , Response
from enum import Enum
from typing import Optional

router = APIRouter(
    prefix="/blog",
    tags=['blog']
)


@router.get("/all")
def get_all_blog(page =10, page_size: Optional[int] = None):
    return {"message": f"all blogs with {page_size} on page {page}"}

@router.get("/{id}/comment/{comment_id}")# cobination of path and query paramter
def get_blog_comment(id:int, comment_id: int, valid:bool = True, username:Optional[str]= None):
    return {"message" : f"blog with id {id} , comment {comment_id}, is {valid} for {username}"}


# @app.get("/blog/all") #order is important
# def get_all_blog():
#     return {"message":"All blogs delivered"}


@router.get("/{id}", status_code= status.HTTP_200_OK)
def get_blog(id : int, response: Response): #uses pydantic for data validation
    if id >5:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"error":f"{id} not found"}
    else:
        response.status_code = status.HTTP_200_OK
        return f"blog with {id}"

    
class BlogType(str, Enum):
    short = 'short'
    story = 'story'
    howto  = 'howto'

@router.get("/type/{type}")
def get_blog_type(type : BlogType):
    return  { "Message" : f"blof type is {type}"}

  