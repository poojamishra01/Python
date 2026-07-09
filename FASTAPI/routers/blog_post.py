from fastapi import APIRouter , Body , Query , Path
from typing import List, Optional
from pydantic import BaseModel

router = APIRouter(
    prefix="/blogs",
    tags=['blog']
)

class BlogModel(BaseModel):
    title:str
    contnt:str
    valid : Optional[bool]

@router.post('/new/{id}/comment/{comment_id}')
def new_blog(blog: BlogModel,
            id:int,
            version : int =1 , 
            content:str = Body(...),
            v: Optional[List[str]] = Query(None),
            comment_id :int = Path(...,gt = 5)
                ):
    return {
        'data':blog,
        'id' : id,
        'version' : version,
        'content': content,
        'version': v,
        'comment_id' : comment_id
    }