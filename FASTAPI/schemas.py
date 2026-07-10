from typing import List

from pydantic import BaseModel
#Articel inside user display
class Article(BaseModel):
    title:str
    content:str
    published: bool
    class Congif():   #this convert the datamodel format to schema format that is written above
        orm_mode = True

class UserBase(BaseModel):
    username:str
    email:str
    passsword:str

class UserDisplay(BaseModel):
    username:str
    email:str
    items: List[Article]= []
    class Congif():   #this convert the datamodel format to schema format that is written above
        orm_mode = True


#User inside Article Display
class User(BaseModel):
    username:str
    id:int
    class Congif():   #this convert the datamodel format to schema format that is written above
        orm_mode = True
        
class ArticleBase(BaseModel):
    title: str
    content:str
    published : bool
    creator_id :int

class ArticleDisplay(BaseModel):
    title: str
    content:str
    published: bool
    user: User
    class Congif():   #this convert the datamodel format to schema format that is written above
        orm_mode = True
