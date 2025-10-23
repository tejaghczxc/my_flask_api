import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "devsecret")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "mysql+pymysql://root:RTBillu7792@127.0.0.1:3306/tejadb")
    SQLALCHEMY_TRACK_MODIFICATIONS = False