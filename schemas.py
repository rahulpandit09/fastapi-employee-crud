from pydantic import BaseModel

class QuestionBase(BaseModel):
    question_text : str

class QuestionCreate(QuestionBase):
    pass

class Question(QuestionBase):
    id: int

    class Config:
        from_attributes = True  


