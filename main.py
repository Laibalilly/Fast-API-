from fastapi import FastAPI

app = FastAPI()
import json
def load_data():
    with open('patient.json','r') as f:
        data = json.load(f)
    return data
@app.get("/")
def root():
    return {"Hello": "zaid"}
    
@app.get('/view')
def view_data():
    data=load_data()
    return data