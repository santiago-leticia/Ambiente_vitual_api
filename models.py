from sqlalchemy import Column, ForeignKey, String, Integer
from sqlalchemy.orm import relationship
from database import Base

class Estudante(Base):
    __tablename__ = 'estudantes'
    id = Column(Integer, primary_key=True, index=True)
    nome= Column(String)
    email = Column(String)
    #esta criando uma relacao entre perfil e estudante
    perfil = relationship("Perfil", 
                          back_populates="estudante",
                          uselist=False,
                          cascade="all, delete-orphan"  
                        )
    

class Perfil(Base):
    __tablename__ = 'perfis'
    id= Column(Integer, primary_key=True, index=True)
    idade= Column(Integer)
    endereco = Column(String)
    #Relacao entre o perfil e o estudante
    estudante_id = Column(
        Integer,
        ForeignKey("estudante.id",
                   unique= True)
        )
    estudante= relationship(
        "Estudante",
        back_populates='Perfil'
    )

class Disciplina(Base):
    __tablename__='disciplina'
    id= Column(Integer, primary_key=True, index=True)
    nome= Column(String, nullable=False)
    descricao=Column(String, nullable=False)
    matriculas= relationship(
        "Matricula",
        back_populates='disciplina',
        cascade="all, delete-orphan"
    )

class Matricula(Base):
    __tablename__="matriculas"

    id= Column(Integer, primary_key=True, index=True)
    estudante_id= Column(Integer, ForeignKey("estudantes.id"))
    estudante= relationship(
        "Estudante",
        back_populates='matriculas'
    )
    disciplina_id= Column(Integer,ForeignKey("disciplinas.id"))
    disciplina= relationship(
        "Disciplina",
        back_populates="matriculas"
    )

class Professor(Base):
    __tablename__= "professores"
    id=Column(Integer, primary_key=True, index=True)
    nome= Column(String, nullable=False)
    estudantes=relationship(
        "Estudante",
        back_populates="professor",
        cascade="all, delete-orphan"
    )
