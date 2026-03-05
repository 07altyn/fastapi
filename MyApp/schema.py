from pydantic import BaseModel, EmailStr
from email_validator import validate_email
class Player(BaseModel):
    name: str
    position: str
    country: str
    team: str
    small_description: str
    goals : int
    assists : int
    model_config = {
        "from_attributes": True
    }

class account(BaseModel):
    email : EmailStr
    password : str
    country : str

class AccountResponse(BaseModel):
    email : EmailStr
    model_config = {
        "from_attributes": True
    }
