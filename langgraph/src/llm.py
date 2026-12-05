from openai import OpenAI

from src.config import (
    LLM_API_KEY,
    LLM_BASE_URL,
    LLM_MODEL,
)

from src.prompt import SYSTEM_PROMPT, build_user_prompt


def create_client():
    kwargs = {
        "api_key": LLM_API_KEY,
    }

    if LLM_BASE_URL:
        kwargs["base_url"] = LLM_BASE_URL

    return OpenAI(**kwargs)


def generate_answer(
    question: str,
    contexts: list[dict],
) -> str:
    client = create_client()

    user_prompt = build_user_prompt(
        question,
        contexts,
    )

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        temperature=0,
    )

    return response.choices[0].message.content or ""