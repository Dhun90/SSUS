from pymongo import MongoClient

try:
    MONGO_URI = "mongodb+srv://dhunsinghthakur78_db_user:dhun182003@cluster0.txzzbsp.mongodb.net/?appName=Cluster0"
    client = MongoClient(MONGO_URI)
    client.admin.command("ping")
    db = client["ssus"]
    students_collection = db["students"]
    marks_collection = db["marks"]
    attendance_collection = db["attendance"]
    bmi_collection = db["bmi_reports"]

    print("MongoDB Connected Successfully")

except Exception as e:
    print("MongoDB Error:",e)