from fastapi import FastAPI
from pymongo import MongoClient

app=FastAPI()

client = MongoClient("mongodb://localhost:27017/")

db = client["student_db"]

students_collection = db["students"]

@app.get("/home")
def check():
        return "done"

@app.get("/db-check")
def database_check():
        try:
                client.admin.command("ping")
                
                return{
                        "message":"MongoDB connection Successfully"
                }
        except Exception as e:
                return{
                        "message":"MongoDB connection Fail",
                        "error":str(e)
                }
                