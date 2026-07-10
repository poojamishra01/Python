from pydantic import BaseModel

class UserBase(BaseModel):
    username:str
    email:str
    passsword:str

class UserDisplay(BaseModel):
    username:str
    email:str
    class Congif():   #this convert the datamodel format to schema format that is written above
        orm_mode = True