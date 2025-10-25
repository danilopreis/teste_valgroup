import os
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")
DOWNLOAD_DIR = os.getenv("DOWNLOAD_DIR")
SITE_URL = os.getenv("SITE_URL")
DB_PATH = os.path.join(os.getcwd(), "data.db")
LOG_DB_PATH = os.path.join(os.getcwd(), "logs.db")
