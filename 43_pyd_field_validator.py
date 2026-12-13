from pydantic import BaseModel, field_validator

class Document(BaseModel):
    title: str

    @field_validator("title")
    @classmethod
    def clean_title(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("title is empty")
        return v.title()

print(Document(title="   typed python  "))
Document(title="   ")
