from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputData(BaseModel):
    text: str

@app.post("/convert")
def convert_text(data: InputData):
    result = data.text.upper()
    return {"converted": result}
