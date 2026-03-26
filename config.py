import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

VIDEOS = [
    ("3Blue1Brown Neural Network", "aircAruvnKk"),
    ("3Blue1Brown Transformers", "wjZofJX0v4M"),
    ("CampusX Deep Learning Hindi", "fHF22Wxuyw4"),
    ("CodeWithHarry ML DL Hindi", "C6YtPJxNULA"),
]