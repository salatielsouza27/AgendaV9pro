import streamlit as st
import pandas as pd

from datetime import date
from datetime import datetime
from datetime import timedelta

from database.connection import SessionLocal

from database.models import (
    Cliente,
    Profissional,
    Servico,
    Agendamento
)

st.set_page_config(
    page_title="Agenda Semanal",
    layout="wide"
)

st.title("📅 Agenda Semanal")

db = SessionLocal()

# =====================================================
# CARREGA DADOS
# =====================================================

clientes = db.query(
    Cliente
).filter(
    Cliente.ativo == True
).all()

profissionais = db.query(
    Profissional
).filter(
    Profissional.ativo == True
).all()

servicos = db.query(
    Servico
).filter(
    Servico.ativo == True
).all()

if not clientes:

    st.warning(
        "Cadastre clientes primeiro."
    )

    st.stop()

if not profissionais:

    st.warning(
        "Cadastre profissionais primeiro."
    )

    st.stop()

if not servicos:

    st.warning(
        "Cadastre serviços primeiro."
    )

    st.stop()

# =====================================================
# NOVO AGENDAMENTO
# =====================================================

with st.expander(
    "➕ Novo Agendamento",
    expanded=True
):

    with st.form(
        "novo_agendamento"
    ):

        cliente_id = st.selectbox(
            "Cliente",
            options=[
                c.id
                for c in clientes
            ],
            format_func=lambda x: next(
                c.nome
                for c in clientes
                if c.id == x
            )
        )

        profissional_id = st.selectbox(
            "Profissional",
            options=[
                p.id
                for p in profissionais
            ],
            format_func=lambda x: next(
                p.nome
                for p in profissionais
                if p.id == x
            )
        )

        servico_id = st.selectbox(
            "Serviço",
            options=[
                s.id
                for s in servicos
            ],
            format_func=lambda x: next(
                s.descricao
                for s in servicos
                if s.id == x
            )
        )

        data_agenda = st.date_
