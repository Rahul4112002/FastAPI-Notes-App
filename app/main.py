from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Notes(BaseModel):
    title: str
    content: str


notes = []


@app.post("/notes")
def create_notes(note: Notes):
    notes.append(note)
    return {"result": "Notes is Created", "Notes": notes}


@app.get("/notes")
def get_notes():
    return {"Notes": notes}
