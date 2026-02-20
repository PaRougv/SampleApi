import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    PORT = int(os.getenv("PORT", 5000))
    MONGO_URI = os.getenv("MONGO_URI")
    MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "texium")
    JWT_SECRET = os.getenv("JWT_SECRET")
    JWT_EXPIRES = int(os.getenv("JWT_EXPIRES", 1))
