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

    id = Column(Integer, primary_key=True, index=True)

    nome = Column(String(150), nullable=False)

    usuario = Column(
        String(100),
        nullable=False,
        unique=True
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
        nullable=False,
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

    agendamentos = relationship(
        "Agendamento",
        back_populates="servico"
    )


# =====================================================
# AGENDAMENTOS
# =====================================================

class Agendamento(Base):

    __tablename__ = "agendamentos"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    cliente_id = Column(
        Integer,
        ForeignKey("clientes.id"),
        nullable=False
    )

    profissional_id = Column(
        Integer,
        ForeignKey("profissionais.id"),
        nullable=False
    )

    servico_id = Column(
        Integer,
        ForeignKey("servicos.id"),
        nullable=False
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

    valor_servico = Column(
        Float,
        default=0
    )

    criado_em = Column(
        DateTime,
        default=datetime.utcnow
    )

    cliente = relationship(
        "Cliente",
        back_populates="agendamentos"
    )

    profissional = relationship(
        "Profissional",
        back_populates="agendamentos"
    )

    servico = relationship(
        "Servico",
        back_populates="agendamentos"
    )


# =====================================================
# MOVIMENTAÇÃO FINANCEIRA
# =====================================================

class MovimentoFinanceiro(Base):

    __tablename__ = "movimentos_financeiros"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    agendamento_id = Column(
        Integer,
        ForeignKey("agendamentos.id")
    )

    data_movimento = Column(
        Date,
        nullable=False
    )

    descricao = Column(
        String(200)
    )

    valor = Column(
        Float,
        nullable=False
    )

    tipo = Column(
        String(20),
        default="Receita"
    )

    forma_pagamento = Column(
        String(50)
    )

    criado_em = Column(
        DateTime,
        default=datetime.utcnow
    )


# =====================================================
# CONFIGURAÇÕES
# =====================================================

class Configuracao(Base):

    __tablename__ = "configuracoes"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    empresa = Column(
        String(200)
    )

    telefone = Column(
        String(50)
    )

    email = Column(
        String(200)
    )

    endereco = Column(
        String(300)
    )

    criado_em = Column(
        DateTime,
        default=datetime.utcnow
    )
