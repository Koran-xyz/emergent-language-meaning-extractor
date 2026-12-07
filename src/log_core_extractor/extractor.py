import locale
import os
from google import genai
from google.genai import types
from .prompts import SYSTEM_PROMPT, build_user_prompt
from .schemas import LogCoreExtraction

class LogCoreExtractor:
    def __init__(self, model="gemini-2.5-flash", api_key=None, host_language=None):
        key = api_key or os.getenv("GEMINI_API_KEY")
        if not key:
            raise ValueError("GEMINI_API_KEY is required")
        self.client = genai.Client(api_key=key)
        self.model = model
        self.host_language = host_language or locale.getlocale()[0] or "en"

    def extract_line(self, expression: str) -> LogCoreExtraction:
        if not expression.strip():
            raise ValueError("Empty expression")
        response = self.client.models.generate_content(
            model=self.model,
            contents=build_user_prompt(expression, self.host_language),
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.1,
                response_mime_type="application/json",
                response_schema=LogCoreExtraction,
            ),
        )
        if response.parsed is None:
            raise RuntimeError("Extraction failed")
        return LogCoreExtraction.model_validate(response.parsed)

    def extract_many(self, expressions):
        return [self.extract_line(x) for x in expressions if x.strip()]
