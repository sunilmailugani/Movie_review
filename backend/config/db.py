from mongoengine import connect

def connect_db():
    connect(db="moview_review_db",host="mongodb://localhost:27017/db_name",alias="default")
    print("db connected")