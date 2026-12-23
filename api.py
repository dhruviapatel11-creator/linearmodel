from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI() #initialization

model=joblib.load("linearmodel.pkl")

class datascience(BaseModel):
    StudyHours:float

@app.get("/")
def testing():
    return{
        "message":"server is running"
    }

#data insert - frontend - user enters study hours 
@app.post("/insert")
def datainsert(x:datascience):
    marks=model.predict([[x.StudyHours]])

    return {
        "your marks are":marks[0]
    }

# yml - docker username and password and hooks from rendor 
# rendor, docker, github repo // same gmail
# docker - uvicorn info , req.txt
