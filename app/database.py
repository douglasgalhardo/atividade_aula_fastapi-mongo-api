from motor.motor_asyncio import AsyncIOMotorClient

MONGO_DETAILS = "mongodb://mongo:27017" 

client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.users_db  # nome do banco
user_collection = database.get_collection("users_collection")
