from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas, database, ai_service

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title='Civic AI Reporting Tool')

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/reports/', response_model=schemas.ReportOut)
async def create_report(report: schemas.ReportCreate, db: Session = Depends(get_db)):
    ai_result = await ai_service.analyze_report(report.title, report.description)

    new_report = models.Report(
        title=report.title,
        description=report.description,
        category='AI Pending',
        ai_analysis=ai_result
    )
    db.add(new_report)
    db.commit()
    db.refresh(new_report)
    return new_report

@app.get('/reports/')
def list_reports(db: Session = Depends(get_db)):
    return db.query(models.Report).all()
