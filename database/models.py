from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Float,
    Date,
    Time,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship

from datetime import datetime

from database.connection import Base


# ==========================
# USUÁRIOS
# ==========================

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


# ==========================
# CLIENTES
# ==========================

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
        Date,
        nullable=True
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


# ==========================
# PROFISSIONAIS
# ==========================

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


# ==========================
# SERVIÇOS
# ==========================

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


# ==========================
# AGENDAMENTOS
# ==========================

class Agendamento(Base):

    __tablename__ = "agendamentos"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    cliente_id = Column(
        Integer,
        ForeignKey("clientes.id")
    )

    profissional_id = Column(
        Integer,
        ForeignKey("profissionais.id")
    )

    servico_id = Column(
        Integer,
        ForeignKey("servicos.id")
    )

    data = Column(
        Date,
        nullable=False
    )

    hora = Column(
        Time,
        nullable=False
    )

    status = Column(
        String(50),
        default="Agendado"
    )

    observacao = Column(
        String(1000)
    )

    criado_em = Column(
        DateTime,
        default=datetime.utcnow
    )

    cliente = relationship(
        "Cliente"
    )

    profissional = relationship(
        "Profissional"
    )

    servico = relationship(
        "Servico"
    )
