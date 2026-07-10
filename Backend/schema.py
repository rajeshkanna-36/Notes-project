from pydantic import BaseModel

class addnotes(BaseModel):

    id : int
    notes : str

class deletenotes():
    id : int

