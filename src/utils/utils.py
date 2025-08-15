import os
from dotenv import load_dotenv
from enum import Enum


def load_env():
    load_dotenv()

    if os.getenv("OPENAI_API_KEY"):
        os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

    if os.getenv("LANGCHAIN_API_KEY"):
        os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

    if os.getenv("LANGCHAIN_TRACING_V2"):
        os.environ["LANGCHAIN_TRACING_V2"] = "true"

    if os.getenv("LANGCHAIN_PROJECT"):
        os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")


class Cusine(Enum):
    Indian = "Indian"
    Maxican = "Maxican"
    Italian = "Italian"
    Chinese = "Chinese"
    Japanese = "Japanese"
    Korean = "Korean"
    Thai = "Thai"
    Vietnamese = "Vietnamese"
    Moroccan = "Moroccan"
    French = "French"
    Spanish = "Spanish"
    German = "German"
    American = "American"
