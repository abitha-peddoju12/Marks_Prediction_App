from pymongo import MONGOClient
import redis
import os
from dotenv import load_dotenv
load_dotenv()
client=MongoClient(os.getenv("MONGO_URL"))
db=client['marks_pred']
user_col=db['users']
mark_col=db['marks']
r=redis.redis (host.os.getenv("REDIS_HOST"),port=os.getenv("REDIS_PORT"))
