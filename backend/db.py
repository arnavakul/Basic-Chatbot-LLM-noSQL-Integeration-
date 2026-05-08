from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

Mongo_URI = os.getenv("MONGO_URI")
client =  MongoClient(Mongo_URI)

db =  client["company_db"]

employees_collections = db["employees"]
users_collection = db["users"]
departments_collection = db["departments"]
projects_collection = db["projects"]
tasks_collection = db["tasks"]