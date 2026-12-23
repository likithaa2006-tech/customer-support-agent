from pydantic import BaseModel, Field, field_validator


class SupportChatRequest(BaseModel):
    """Customer question sent to the support agent."""

    question: str = Field(min_length=1, max_length=2000)
    order_id: int | None = None

    @field_validator("question")
    @classmethod
    def question_must_have_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Question cannot be empty.")
        return cleaned

    @field_validator("order_id")
    @classmethod
    def order_id_must_be_positive(cls, value: int | None) -> int | None:
        if value is not None and value < 1:
            raise ValueError("Order ID must be a positive integer.")
        return value


class SupportChatResponse(BaseModel):
    """Grounded answer, plus whether a human must take the question."""

    answer: str
    escalation_required: bool
