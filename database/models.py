from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    Date,
    DateTime,
    Time,
    ForeignKey
)

from sqlalchemy.orm import relationship

from database.connection import Base


# =====================================================
# USUÁRIOS
# =====================================================

class Usuario(Base):

    __tablename__ = "usuarios"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    nome = Column(
        String(150),
        nullable=False
    )

    usuario = Column(
        String(100),
        unique=True,
        nullable=False
    )

    senha = Column(
        String(255),
        nullable=False
    )

    perfil = Column(
        String(50),
        default="Administrador"
    )

    ativo = Column(
        Boolean,
        default=True
    )

    criado_em = Column(
        DateTime,
        default=datetime.utcnow
    )


# =====================================================
# CLIENTES
# =====================================================

class Cliente(Base):

    __tablename__ = "clientes"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    nome = Column(
        String(200),
        nullable=False
    )

    telefone = Column(
        String(50)
    )

    whatsapp = Column(
        String(50)
    )

    email = Column(
        String(200)
    )

    nascimento = Column(
        Date
    )

    observacoes = Column(
        String(1000)
    )

    ativo = Column(
        Boolean,
        default=True
    )

    criado_em = Column(
        DateTime,
        default=datetime.utcnow
    )

    agendamentos = relationship(
        "Agendamento",
        back_populates="cliente"
    )


# =====================================================
# PROFISSIONAIS
# =====================================================

class Profissional(Base):

    __tablename__ = "profissionais"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    nome = Column(
        String(200),
        nullable=False
    )

    telefone = Column(
        String(50)
    )

    especialidade = Column(
        String(150)
    )

    comissao = Column(
        Float,
        default=0
    )

    ativo = Column(
        Boolean,
        default=True
    )

    criado_em = Column(
        DateTime,
        default=datetime.utcnow
    )

    agendamentos = relationship(
        "Agendamento",
        back_populates="profissional"
    )


# =====================================================
# SERVIÇOS
# =====================================================

class Servico(Base):

    __tablename__ = "servicos"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    descricao = Column(
        String(200),
        nullable=False
    )

    categoria = Column(
        String(100)
    )

    valor = Column(
        Float,
        default=0
    )

    duracao = Column(
        Integer,
        default=30
    )

    ativo = Column(
        Boolean,
        default=True
    )

    criado_em = Column(
        DateTime,
        default=datetime.utcnow
    )

    agendamentos
