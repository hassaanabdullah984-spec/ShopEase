
import os
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv


# ==============================================
# LOAD ENVIRONMENT VARIABLES
# ==============================================

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME")


# ==============================================
# VALIDATE CONFIGURATION
# ==============================================

if not MONGODB_URI:
    raise ValueError("MONGODB_URI is missing from .env file.")

if not DB_NAME:
    raise ValueError("DB_NAME is missing from .env file.")


# ==============================================
# MONGODB CONNECTION
# ==============================================

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000,
    connectTimeoutMS=5000
)


# ==============================================
# SELECT DATABASE
# ==============================================

db = client[DB_NAME]


# ==============================================
# TEST DATABASE CONNECTION
# ==============================================

try:

    client.admin.command("ping")

    print("MongoDB Connected Successfully!")
    print("Database:", DB_NAME)

except PyMongoError as error:

    print("MongoDB Connection Error:", error)
