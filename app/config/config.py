import os
from dotenv import load_dotenv
load_dotenv()

class config:
    APP_NAME=os.getenv("APP_NAME" , "VaniSetu")
    SECRET_KEY = os.getenv("SARVAM_API_KEY")


class DevelopementConfig(config):
    DEBUG=True


class TestingConfig(config):
    TESTING=True


class ProductionConfig(config):
    TESTING=False
    TESTING=False
