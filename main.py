from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, Schemas
from database import engine, SessionLocal
from typing import List
from sqlalchemy.orm import joinedload

models.Base.metadata.create_all(bind=engine)

app= FastAPI()

def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/estudantes/', response_model=Schemas.Estudante)
def criar_estudante(
    estudante: Schemas.EstudanteCreate,
    db: Session= Depends(get_db)
    ):
    db_estudante = models.Estudante(
        nome= estudante.nome,
        perfi = models.Perfil(**estudante.perfil.dict())
    )
    db.add(db_estudante)
    db.commit()
    db.refresh(db_estudante)
    return db_estudante

@app.get('/estudantes/', response_model=List[Schemas.Estudante])
def listar_estudantes(db: Session = Depends(get_db)):
    estudantes = db.query(models.Estudante).options(
        joinedload(models.Estudante.perfil)
    ).all()
    return estudantes

@app.post('disciplinas/', response_model=Schemas.Disciplina)
def criar_disciplina(
    disciplina: Schemas.DisciplinaCreate,
    db: Session= Depends(get_db)
):
    db_disciplina = models.Disciplina(**disciplina.dict())
    db.add(db_disciplina)
    db.commit()
    db.refresh(db_disciplina)
    return db_disciplina

@app.get('/disciplinas/', response_model=List[Schemas.Disciplina])
def listar_disciplinas(db: Session = Depends(get_db)):
    return db.query(models.Disciplina).all()

@app.post('/professores/', response_model=Schemas.Professor)
def criar_proferssor(
    professor: Schemas.Professor,
    db: Session= Depends(get_db)
):
    db_professor= models.Professor(**professor.dict())
    db.add(db_professor)
    db.commit()
    db.refresh(db_professor)
    return db_professor

@app.get('/professores/', response_model=List[Schemas.Professor])
def listar_professores(db: Session = Depends(get_db)):
    return db.query(models.Professor).all()

@app.post('/matriculas/', response_model=Schemas.Matricula)
def criar_matricula(
    matriccula: Schemas.MatriculaCreate,
    db: Session= Depends(get_db)
):
    db_matricula= models.Matricula(**matriccula.dict())
    db.add(db_matricula)
    db.commit()
    db.refresh(db_matricula)
    return db_matricula

@app.get('/matriculas/', response_model=List[Schemas.Matricula])
def listar_matriculas(db: Session = Depends(get_db)):
    return db.query(models.Matricula).all()
