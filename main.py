from fastapi import FastAPI, Depends,HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#Create a post
@app.post("/questions/", response_model=schemas.Question)
def create_question(question: schemas.QuestionCreate, db: Session = Depends(get_db)):
    db_question = models.Questions(question_text=question.question_text)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question

#Read all(get all question)
@app.get("/questions/", response_model=list[schemas.Question])
def get_questions(db: Session = Depends(get_db)):
    return db.query(models.Questions).all()


@app.get("/questions/{question_id}",response_model=schemas.Question)
def get_question_by_id(question_id: int,db:Session=Depends(get_db)):
    questions = db.query(models.Questions).filter(models.Questions.id == question_id).first()
    if not questions:
        raise HTTPException(status_code=404, detail="question not found")
    return questions


@app.put("/questions/{question_id}", response_model=schemas.Question)
def update_question(question_id: int, updated_question: schemas.QuestionCreate, db: Session = Depends(get_db)):
    question = db.query(models.Questions).filter(models.Questions.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    question.question_text = updated_question.question_text

    db.commit()
    db.refresh(question)
    return question


#deleate
@app.delete("/questions/{question_id}")
def delete_question(question_id: int, db: Session = Depends(get_db)):
    question = db.query(models.Questions).filter(models.Questions.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question delete not found")
    
    db.delete(question)
    db.commit()
    return {"message": "Question deleted successfully"}
