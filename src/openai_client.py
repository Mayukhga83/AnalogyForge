"""Small wrapper around the OpenAI Responses and Embeddings APIs."""

from __future__ import annotations

from typing import TypeVar

from openai import OpenAI
from pydantic import BaseModel
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

T = TypeVar("T", bound=BaseModel)


class OpenAIService:
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)

    @retry(
        wait=wait_exponential(multiplier=1, min=1, max=12),
        stop=stop_after_attempt(3),
        retry=retry_if_exception_type(Exception),
        reraise=True,
    )
    def parse(
        self,
        *,
        model: str,
        system_prompt: str,
        user_prompt: str,
        schema: type[T],
        reasoning_effort: str | None = None,
    ) -> T:
        kwargs: dict = {
            "model": model,
            "input": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "text_format": schema,
        }
        if reasoning_effort and model.startswith("gpt-5"):
            kwargs["reasoning"] = {"effort": reasoning_effort}

        response = self.client.responses.parse(**kwargs)
        parsed = response.output_parsed
        if parsed is None:
            raise RuntimeError("The model returned no parsed structured output.")
        return parsed

    @retry(
        wait=wait_exponential(multiplier=1, min=1, max=10),
        stop=stop_after_attempt(3),
        retry=retry_if_exception_type(Exception),
        reraise=True,
    )
    def embed(self, texts: list[str], model: str) -> list[list[float]]:
        cleaned = [text.replace("\n", " ").strip() for text in texts]
        response = self.client.embeddings.create(model=model, input=cleaned)
        ordered = sorted(response.data, key=lambda item: item.index)
        return [item.embedding for item in ordered]
