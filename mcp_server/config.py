import os

class Config:
    ALLOWED_DIRECTORIES = ["./data", "./experiments"]
    SERVER_PORT = 8000
    SERVER_HOST = "127.0.0.1"
    DEBUG = True

settings = Config()
