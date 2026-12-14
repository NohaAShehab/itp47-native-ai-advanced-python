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

ss= Document(title="   typed python  ")
# ss2 = Document(title="   ")

ss2  = Document(title="ITI")
# ss2.title = "                   "
ss2.title=ss2.clean_title("   iti ai   ")

ss2.title=  ss2.clean_title("                       ")
