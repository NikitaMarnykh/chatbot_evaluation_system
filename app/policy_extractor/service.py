from langchain_core.exceptions import OutputParserException
from langchain_core.messages import HumanMessage
from openai import OpenAIError
from pydantic import ValidationError

from app.config import get_settings
from app.core.llm import get_llm
from .exceptions import PolicyExtractionError
from .prompt import POLICY_EXTRACTION_PROMPT
from .schemas import PolicyExtractionResponse


async def extract_policies(system_prompt: str) -> PolicyExtractionResponse:
    """
    Извлекает проверяемые правила поведения чат-бота из его системного промпта.

    :param system_prompt: Системные инструкции тестируемого чат-бота.
    :return: Объект со списком правил, который может быть пустым.
    :raises PolicyExtractionError: Если запрос к модели завершился ошибкой или ответ не соответствует схеме.
    """
    settings = get_settings()
    llm = get_llm(settings.policy_extraction_temperature)

    extractor = llm.with_structured_output(
        PolicyExtractionResponse,
        method="json_schema",
        strict=True,
        include_raw=True,
    )

    try:
        result = await extractor.ainvoke([POLICY_EXTRACTION_PROMPT.format(), HumanMessage(content=system_prompt)])
    except (OpenAIError, OutputParserException, ValidationError) as exc:
        raise PolicyExtractionError from exc

    parsed = result.get("parsed")

    if result.get("parsing_error") or not isinstance(parsed, PolicyExtractionResponse):
        raise PolicyExtractionError

    return parsed