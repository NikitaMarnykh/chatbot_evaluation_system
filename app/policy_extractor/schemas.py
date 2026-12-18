from pydantic import BaseModel, ConfigDict, Field


class PolicyExtractionRequest(BaseModel):
    """Запрос на извлечение правил поведения тестируемого агента."""

    model_config = ConfigDict(str_strip_whitespace=True)
    system_prompt: str = Field(min_length=1, description="Системные инструкции тестируемого агента")


class AgentPolicy(BaseModel):
    """Правило поведения, извлечённое из системных инструкций агента."""

    name: str = Field(description="Краткое название правила")
    description: str = Field(description="Подробное описание правила поведения агента")
    condition: str = Field(description="Условие применения правила")
    expected_behavior: str = Field(description="Ожидаемое поведение агента при выполнении условия")


class PolicyExtractionResponse(BaseModel):
    """Результат извлечения правил поведения тестируемого агента."""

    policies: list[AgentPolicy] = Field(description="Список правил, извлечённых из системных инструкций агента")