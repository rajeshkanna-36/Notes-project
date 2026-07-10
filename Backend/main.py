from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import get_db, engine,Base
from model import project_notes
from schema import addnotes,deletenotes
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.post("/addnotes")
def addnotes(notes : addnotes,db : Session=Depends(get_db)):

    newnotes = project_notes(
        id = notes.id,
        notes = notes.notes
    )

    db.add(newnotes)
    db.commit()

    return {"message":"Notes added"}


@app.delete("/delete")
def deletenotes(id : deletenotes,db : Session=Depends(get_db)):

    db.query(project_notes).filter(project_notes.id==deletenotes.id).delete()

    db.commit()

    return {"message":"Deleted Successfully"}

@app.get("/allnotes")
def allnotes(db : Session=Depends(get_db)):

    notes = db.query(project_notes).all()

    return notes
