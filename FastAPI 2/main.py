from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def hello():
    return {'message':'Hello Parmeet FastAPI'}

@app.get('/About')

def About():
    return {'message': "CampusX is an education platform where you can learn AI"}
