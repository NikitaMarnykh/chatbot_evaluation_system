from functools import lru_cache

from langchain_openai import ChatOpenAI

from app.config import get_settings


@lru_cache(maxsize=3)
def get_llm(temperature: float) -> ChatOpenAI:
    """
    Создаёт или возвращает кешированный клиент языковой модели.

    :param temperature: Температура генерации ответа.
    :return: Клиент ChatOpenAI с заданной температурой.
    """
    settings = get_settings()

    return ChatOpenAI(
        model=settings.llm_model,
        base_url=str(settings.llm_base_url),
        api_key=settings.llm_api_key,
        temperature=temperature,
        timeout=45,
        max_retries=1,
    )