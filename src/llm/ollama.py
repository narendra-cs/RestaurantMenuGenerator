from langchain_ollama import ChatOllama


def get_llm(model_name: str = "llama3.2", temperature: float = 1):
    return ChatOllama(model=model_name, temperature=temperature)
