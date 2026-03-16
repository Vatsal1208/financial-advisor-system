# Opens a connection (engine) to MySQL database using SQLAlchemy

from sqlalchemy import create_engine
from dotenv import load_dotenv
import urllib.parse
import os

load_dotenv()

username = os.getenv("DB_USERNAME")
password = urllib.parse.quote(os.getenv("DB_PASSWORD", ""))
host = os.getenv("DB_HOST")
database = os.getenv("DB_NAME")

url = f"mysql+pymysql://{username}:{password}@{host}/{database}"
engine = create_engine(url)
