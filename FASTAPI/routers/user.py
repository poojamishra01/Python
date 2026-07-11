from typing import List

from fastapi import APIRouter, Depends
from schemas import UserBase, UserDisplay
from sqlalchemy.orm.session import Session
from db.database import get_db
from db import db_user
from auth.oauth2 import get_current_user

router = APIRouter(
    prefix='/user',
    tags=['user']
)


#create 
@router.post('/', response_model= UserDisplay)
def user_new(request : UserBase, db : Session = Depends(get_db)):
    return db_user.create_user(db, request)

#read
@router.get('/all', response_model=List[UserDisplay],)
def read_all_user(db:Session = Depends(get_db),username :str = Depends(get_current_user)):
    return db_user.get_all_users(db)

@router.get('/{id}', response_model=UserDisplay)
def real_user_by_id(id:int, db:Session = Depends(get_db),username :str = Depends(get_current_user)):
    return db_user.get_db_user(db,id)

#update
@router.post('/{id}/update')
def update_user(id:int, request:UserBase, db:Session = Depends(get_db),username :str = Depends(get_current_user)):
    return db_user.update_user(db, id, request)


#delete
@router.get('/{id}/delete')
def delete_user(id:int, db:Session = Depends(get_db),username :str = Depends(get_current_user)):
    return db_user.deleted_user(db,id)