from pydantic import BaseModel,Field
from typing import Optional
from enum import Enum

class received_datas(BaseModel):
    prompt:str
    a:int
    b:int

class issue_priority(str,Enum):
    low="low"
    medium="medium"
    high="high"    

class send_datas(BaseModel):
    id:str 
    priority:Optional[issue_priority] = None
    prompt:Optional[str] = Field(min_length=1,max_length=100)
    a:Optional[int]=None
    b:Optional[int]=None
    result:Optional[int]=None

class issue_out(BaseModel):
    id:str
    priority:issue_priority
    prompt:str
    a:int
    b:int
    result:int
