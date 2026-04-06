import instructor
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam, ChatCompletionSystemMessageParam, ChatCompletionUserMessageParam
from pydantic import BaseModel
from typing import Type, TypeVar

ai_model_name = "gemma-4-E2B-it-Q4_K_M.gguf:latest"
T = TypeVar('T', bound=BaseModel)

client = instructor.from_openai(
    OpenAI(base_url="http://localhost:11434/v1", api_key="ollama"),
    mode=instructor.Mode.JSON
)

def extract_data(text: str, response_model: Type[T]) -> T:
    system_msg: ChatCompletionSystemMessageParam = {
        "role": "system",
        "content": "You are a precise data extractor. Return ONLY data that matches the schema, without any additional text."
    }
    user_msg: ChatCompletionUserMessageParam = {
        "role": "user",
        "content": f"Analyze the text below and extract the information from it:\n\n{text}"
    }
    messages_instructions: list[ChatCompletionMessageParam] = [system_msg, user_msg]

    return client.chat.completions.create(
        model=ai_model_name,
        response_model=response_model,
        temperature=0.0,
        messages=messages_instructions,
    )