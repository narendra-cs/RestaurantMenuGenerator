import os
import json
from typing import Union
from langchain.prompts import ChatPromptTemplate
from langchain.chains import SequentialChain, LLMChain
from src.utils.utils import Cusine
from src.llm.openai import get_llm as get_openai_llm
from src.llm.ollama import get_llm as get_ollama_llm


class MenuGenerator:
    def __init__(self, cusine: Union[str, Cusine]):
        self.llm = self.__get_llm()
        self.cusine = cusine.value if isinstance(cusine, Cusine) else cusine

    def __get_llm(self):
        if "OPENAI_API_KEY" not in os.environ:
            print(
                "OPENAI_API_KEY not found in environment variables. Falling back to ollama llm"
            )
            return get_ollama_llm(model_name="llama3.2", temperature=1)
        else:
            print("Using OpenAI llm")
            return get_openai_llm(model_name="gpt-3.5-turbo", temperature=1)

    def __restaurant_name_prompt(self):
        prompt = ChatPromptTemplate(
            messages=[
                ("system", "You are a restaurant name generator"),
                (
                    "human",
                    """I want to open a restaurant for {cusine} food.
                    Please suggest a fancy name for the restaurant following the rules:
                    
                    1. Name should be unique and catchy.
                    2. Name should be related to the cusine.
                    3. Name should be easy to spell and pronounce.
                    4. Name should be memorable.
                    5. Name should be short and easy to remember.
                    6. Please suggest only one name.
                    
                    Output Format: Output should be in plain text without any additional information and backticks or quotes.
                    
                    Example: 'Taste of Tandoor'
                    """,
                ),
            ],
            input_variables=["cusine"],
        )

        return prompt

    def __menu_prompt(self):
        prompt = ChatPromptTemplate(
            messages=[
                ("system", "You are a restaurant menu generator"),
                (
                    "human",
                    """I want to open a restaurant for {cusine} food, named {restaurant_name}.
                    Suggest food items for the menu of the restaurant following the rules:
                    
                    ######
                    Rules:
                    1. Menu should be unique and catchy.
                    2. Menu should be related to the cusine.
                    3. Menu should be easy to spell and pronounce.
                    4. Menu should be memorable.
                    5. Menu should be short and easy to remember.
                    6. Please suggest only menu item names. 
                    7. Menu should be related to the restaurant name.
                    8. Do not add any additional information or backticks or quotes.
                    ######
                    
                    Output format: Output should be a comma separated list of menu items, without any additional information or backticks or quotes.
                    
                    Example: 'Masala Mania, Sizzling Samosas, Curry Delight, Tandoori Temptation, Chaat Craze'
                    """,
                ),
            ],
            input_variables=["cusine", "restaurant_name"],
        )

        return prompt

    def generate_menu(self):
        restaurant_name_chain = LLMChain(
            llm=self.llm,
            prompt=self.__restaurant_name_prompt(),
            output_key="restaurant_name",
        )

        menu_chain = LLMChain(
            llm=self.llm, prompt=self.__menu_prompt(), output_key="menu_items"
        )

        chain = SequentialChain(
            chains=[restaurant_name_chain, menu_chain],
            input_variables=["cusine"],
            output_variables=["restaurant_name", "menu_items"],
            verbose=True,
        )

        response = chain({"cusine": self.cusine})

        try:
            menu = {
                "restaurant_name": response["restaurant_name"]
                .strip()
                .replace("\n", "")
                .replace("`", "")
                .replace("'", ""),
                "cusine": self.cusine,
                "menu": (
                    response["menu_items"]
                    .strip()
                    .replace("\n", "")
                    .replace("`", "")
                    .split(",")
                    if response["menu_items"]
                    else []
                ),
            }
        except json.decoder.JSONDecodeError as e:
            print("Error loading response as json")
            menu = {
                "restaurant_name": response["restaurant_name"]
                .strip()
                .replace("\n", "")
                .replace("`", "")
                .replace("'", ""),
                "cusine": self.cusine,
                "menu": [],
            }
        return menu
