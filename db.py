from pymongo import MongoClient
from pymongo.errors import ConfigurationError
from config import Config

client = MongoClient(Config.MONGO_URI)

try:
    db = client.get_default_database()
except ConfigurationError:
    db = client[Config.MONGO_DB_NAME]

users_collection = db["users"]
