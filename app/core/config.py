from dotenv import load_dotenv
import os

load_dotenv()


class Config:
    PASSWORD_LENGTH = int(
        os.getenv("PASSWORD_LENGTH", 16)
    )