from pydantic import BaseModel, validator, Field
from enum import Enum
from typing import Annotated, get_type_hints, get_origin, get_args

from functools import wraps

class Roles(Enum):
    ADMIN = 'admin'
    USER = 'user'

class User(BaseModel):
    age: Annotated[int, Field(ge=18, le=60)]
    role  : Roles        
    name  : str
    email : str
    
    @validator('email', pre=True)
    def email_validator(cls, value) :
        if '@' not in value:
            raise ValueError('Invalid email format')
        return value 
