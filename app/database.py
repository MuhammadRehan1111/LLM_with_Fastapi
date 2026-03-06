import pymongo
from pymongo import MongoClient

MONGO_URL="mongodb+srv://mianrehanshab_db_user:Rehan12!@database.7jfkhwp.mongodb.net/"
client=MongoClient(MONGO_URL)


db=client["database"]
print("Database selected",db.name)

client.list_database_names()


users_collection= db["users"]
analysis_collection=db["analyses"]

def serialize_doc(doc):
    doc.pop("_id", None)
    return doc