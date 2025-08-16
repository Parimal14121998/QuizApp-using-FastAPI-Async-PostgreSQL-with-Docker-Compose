
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import engine, AsyncSessionMaker, Base, get_async_db
import models
from sqlalchemy.orm import joinedload
from typing import List, Annotated
from sqlalchemy import select
import asyncio
from sqlalchemy.exc import OperationalError
from schemas import QuestionBase

app = FastAPI()


@app.on_event("startup")
async def on_startup():
    for i in range(10):  # retry up to 10 times
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            print("✅ Database connected and initialized")
            break
        except OperationalError:
            print("⏳ Database not ready, retrying...")
            await asyncio.sleep(2)


dp_dependency = Annotated[AsyncSession, Depends(get_async_db)]

@app.post('/createquestion')
async def createquestion(question: QuestionBase, db: dp_dependency):
    db_question = models.Question(question_text = question.question_text)
    db.add(db_question)
    await db.commit()
    await db.refresh(db_question)

    for choice in question.choices:
        db_choice = models.Choice(choice_text = choice.choice_text, is_correct = choice.is_correct, question_id = db_question.id)
        db.add(db_choice)
    await db.commit()

    return db_question.id


@app.get('/getquestiondetailsbyid/{questionid}', response_model=QuestionBase)
async def getquestiondetails(questionid: int, db: dp_dependency):
    stmt = (
        select(models.Question)
        .options(joinedload(models.Question.choices))
        .filter(models.Question.id == questionid)
    )
    result = await db.execute(stmt)
    question = result.scalars().first()

    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    return question


@app.get("/allquestions", response_model=List[QuestionBase])
async def list_questions(db: AsyncSession = Depends(get_async_db)):
    stmt = select(models.Question).options(joinedload(models.Question.choices))
    result = await db.execute(stmt)
    questions = result.unique().scalars().all()
    '''if not used unique;happens because you used .options(joinedload(...)) on a one-to-many relationship (Question.choices). SQLAlchemy returns duplicate parent rows (one per choice) unless you tell it to collapse duplicates with .unique().'''
    return questions

