from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional
class issue_status(str,Enum):# Enum inhert from str to make sure the swagger shows the values as string
    open="Open"
    in_progress="In_progress"
    closed="Closed"
class issue_priority(str,Enum):
    high="HIGH"
    medium="MEDIUM"
    low="LOW"   
class issue_Base(BaseModel):
    title: str=Field(min_length=3,max_length=25)
    issue_descrption: Optional[str]=Field(max_length=150)
    priority: issue_priority=issue_priority.medium
class issue_create(issue_Base):
    title: Optional[str] =Field(min_length=3,max_length=25)
    issue_descrption: Optional[str]=Field(min_length=10 , max_length=150)
    priority: Optional[issue_priority]=None



class issue_update(BaseModel):
    title: Optional[str]=Field(None,max_length=25)
    issue_descrption: Optional[str]=Field(None,max_length=150)
    priority:Optional[issue_priority]=None
    status: Optional[issue_status]=None
class issue_out(BaseModel):
    id: str
    title: str
    description: str
    status: issue_status
    priority: issue_priority