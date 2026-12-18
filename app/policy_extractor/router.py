from fastapi import APIRouter, HTTPException, status

from .exceptions import PolicyExtractionError
from .schemas import PolicyExtractionRequest, PolicyExtractionResponse
from .service import extract_policies


router = APIRouter(prefix="/policies", tags=["Правила"])


@router.post(
    "/extract",
    summary="Извлечение правил поведения чат-бота",
    responses={502: {"description": "Ошибка получения ответа языковой модели"}},
)
async def extract_agent_policies(request: PolicyExtractionRequest) -> PolicyExtractionResponse:
    """
    Обрабатывает запрос на извлечение правил поведения тестируемого агента.

    :param request: Запрос с системным промптом тестируемого агента.
    :return: Объект со списком извлечённых правил поведения агента.
    :raises HTTPException: Если сервис не смог получить корректный ответ языковой модели.
    """
    try:
        return await extract_policies(request.system_prompt)
    except PolicyExtractionError as exc:
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, "Не удалось получить правила от модели") from exc