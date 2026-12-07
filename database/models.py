from sqlalchemy import *
from database.connection import Base
class Cliente(Base):
 __tablename__="clientes"
 id=Column(Integer,primary_key=True)
 nome=Column(String(200))
 telefone=Column(String(50))
class Profissional(Base):
 __tablename__="profissionais"
 id=Column(Integer,primary_key=True)
 nome=Column(String(200))
 especialidade=Column(String(100))
class Servico(Base):
 __tablename__="servicos"
 id=Column(Integer,primary_key=True)
 descricao=Column(String(200))
 valor=Column(Float)