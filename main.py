from fastapi import FastAPI
from pymongo import MongoClient

app=FastAPI()

client = MongoClient("mongodb://localhost:27017/")

db = client["student_db"]

students_collection = db["students"]

@app.get("/home")
def check():
        return "done"