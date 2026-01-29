from typing import List, Optional 
from pydantic import BaseModel




class Perfil(BaseModel):
    id: int
    idade: int
    endereco: str

    class Config:
        from_attributes = True

class PerfilCreate(BaseModel):
    idade: int 
    endereco: str


class Estudante(BaseModel):
    id: int
    nome: str
    perfil: Optional[Perfil]= None 

    class Config:
        from_attributes = True

class EstudanteCreate(BaseModel):
    nome: str
    email: str
    perfil: PerfilCreate 

#Disciplina

class Disciplina(BaseModel):
    id: int
    nome: str
    descricao: str

class DisciplinaCreate(BaseModel):
    nome: str
    descricao: str

#Matricula

class Matricula(BaseModel):
    estudante_id: int
    disciplina_id: int

    class Config:
        from_attrributes = True

class MatriculaCreate(BaseModel):
    estudante_id: int 
    disciplina_id: int

#Professor

class Professor(BaseModel):
    nome: str

    class Config:
        from_attributes= True

class ProfessorCreate(BaseModel):
    nome:str



