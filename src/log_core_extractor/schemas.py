from typing import Literal
from pydantic import BaseModel, model_validator

class LogCoreExtraction(BaseModel):
    core_meaning: str | None
    temporary_labels: list[str]
    confidence: Literal["high", "mid", "low"]

    @model_validator(mode="after")
    def normalize(self):
        if not self.core_meaning or not self.core_meaning.strip():
            self.core_meaning = None
            self.temporary_labels = []
            self.confidence = "low"
        elif not any(label.strip() for label in self.temporary_labels):
            raise ValueError("A supported meaning requires a provisional label")
        return self
