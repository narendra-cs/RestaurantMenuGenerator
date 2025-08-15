from typing import Optional
from langchain_openai import ChatOpenAI


def get_llm(
    model_name: str = "gpt-3.5-turbo",
    temperature: float = 1,
    max_tokens: Optional[int] = None,
):
    return ChatOpenAI(
        model=model_name,
        temperature=temperature,
        max_tokens=max_tokens,
        model_kwargs={"top_p": 1, "frequency_penalty": 0, "presence_penalty": 0},
    )
