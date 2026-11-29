from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["food_delivery_db"]

collection = db["orders"]

print("MongoDB Connected Successfully!")

print("Total Orders:", collection.count_documents({}))