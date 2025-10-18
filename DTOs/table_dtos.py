from pydantic import BaseModel

class TableRead(BaseModel):
    id: int
    number: int

    class Config:
        orm_mode = True

class TableWrite(BaseModel):
    number: int