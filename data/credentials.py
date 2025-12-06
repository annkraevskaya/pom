import os  # Для работы с переменными окружения
from dotenv import load_dotenv   # Для загрузки переменных из .env файла
load_dotenv()



class Credentials:



        LOGIN = os.getenv("LOGIN")
        PASSWORD = os.getenv("PASSWORD")





