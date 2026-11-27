import os

from dotenv import load_dotenv


load_dotenv()


TOKEN = os.getenv('TOKEN')
WEB_APP_URL = os.getenv('WEB_APP_URL')