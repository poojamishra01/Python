from typing import List

from fastapi import APIRouter, Depends
from schemas import ArticleBase, ArticleDisplay
from sqlalchemy.orm.session import Session
from db.database import get_db
from db import db_article
from exception import StoryException
from auth.oauth2 import get_current_user

router = APIRouter(
    prefix='/article',
    tags=['article']
)

@router.post('/', response_model= ArticleDisplay)
def create_article(request: ArticleBase,db: Session = Depends(get_db),username :str = Depends(get_current_user)):
    if request.content.startswith("Once upon a time".casefold()):
        raise StoryException("No story please! ")
    return db_article.create_article(db,request)

@router.get('/{id}', response_model = ArticleDisplay)
def dipslay_article(id:int, db:Session = Depends(get_db), username :str = Depends(get_current_user)):
    return db_article.get_article(db, id)