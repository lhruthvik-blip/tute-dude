from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

mongo_uri = "mongodb+srv://lhruthvik_db_user:Hail21naga@cluster0.k98jo2p.mongodb.net/?appName=Cluster0"

try:
    client = MongoClient(mongo_uri, server_api=ServerApi('1'))
    client.admin.command('ping')
    print("✓ MongoDB connection successful!")
except Exception as e:
    print(f"✗ Connection failed: {str(e)}")