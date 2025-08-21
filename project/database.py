from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os


host='db' #'127.0.0.1'
user='user'
password='password'
port=5432
db_name='url_db'
url = os.getenv("BASE_URL")

def get_connection():
    #url = f'postgresql://{user}:{password}@{host}:{port}/{db_name}'
    return create_engine(url)

engine = get_connection()
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

