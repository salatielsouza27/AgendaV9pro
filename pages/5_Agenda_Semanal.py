import streamlit as st
import pandas as pd

from datetime import date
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

clientes = (
    db.query(Cliente)
    .filter(Cliente.ativo.is_(True))
    .order_by(Cliente.nome)
    .all()
)

profissionais = (
    db.query(Profissional)
    .filter(Profissional.ativo.is_(True))
    .order_by(Profissional.nome)
    .all()
)

servicos = (
    db.query(Servico)
    .filter(Servico.ativo.is_(True))
    .order_by(Servico.descricao)
    .all()
)

if not clientes:
    st.warning("Cadastre clientes antes de agendar.")
    st.stop()

if not profissionais:
    st.warning("Cadastre profissionais antes de agendar.")
    st.stop()

if not servicos:
    st.warning("Cadastre serviços antes de agendar.")
    st.stop()

# =====================================================
# NOVO AGENDAMENTO
# =====================================================

with st.expander(
    "➕ Novo Agendamento",
    expanded=True
):

    with st.form("novo_agendamento"):

        cliente_id = st.selectbox(
            "Cliente",
            options=[c.id for c in clientes],
            format_func=lambda x: next(
                c.nome
                for c in clientes
                if c.id == x
            )
        )

        profissional_id = st.selectbox(
            "Profissional",
            options=[p.id for p in profissionais],
            format_func=lambda x: next(
                p.nome
                for p in profissionais
                if p.id == x
            )
        )

        servico_id = st.selectbox(
            "Serviço",
            options=[s.id for s in servicos],
            format_func=lambda x: next(
                s.descricao
                for s in servicos
                if s.id == x
            )
        )

        data_agenda = st.date_input(
            "Data",
            value=date.today()
        )

        hora_agenda = st.time_input(
            "Hora"
        )

        status = st.selectbox(
            "Status",
            [
                "Agendado",
                "Confirmado",
                "Concluído",
                "Cancelado",
                "Faltou"
            ]
        )

        observacao = st.text_area(
            "Observação"
        )

        salvar = st.form_submit_button(
            "Salvar Agendamento"
        )

        if salvar:

            if data_agenda < date.today():

                st.error(
                    "Não é permitido agendar em datas passadas."
                )

            else:

                conflito = (
                    db.query(Agendamento)
                    .filter(
                        Agendamento.profissional_id == profissional_id,
                        Agendamento.data == data_agenda,
                        Agendamento.hora == hora_agenda,
                        Agendamento.status != "Cancelado"
                    )
                    .first()
                )

                if conflito:

                    st.error(
                        "Horário já reservado para este profissional."
                    )

                else:

                    servico = (
                        db.query(Servico)
                        .filter(
                            Servico.id == servico_id
                        )
                        .first()
                    )

                    try:

                        novo = Agendamento(
                            cliente_id=cliente_id,
                            profissional_id=profissional_id,
                            servico_id=servico_id,
                            data=data_agenda,
                            hora=hora_agenda,
                            status=status,
                            observacao=observacao,
                            valor_servico=servico.valor
                        )

                        db.add(novo)
                        db.commit()

                        st.success(
                            "Agendamento realizado com sucesso."
                        )

                        st.rerun()

                    except Exception as e:

                        db.rollback()
                        st.error(str(e))

# =====================================================
# FILTRO PERÍODO
# =====================================================

st.divider()

col1, col2 = st.columns(2)

with col1:

    data_inicial = st.date_input(
        "Data Inicial",
        value=date.today() - timedelta(days=7)
    )

with col2:

    data_final = st.date_input(
        "Data Final",
        value=date.today() + timedelta(days=7)
    )

# =====================================================
# LISTAGEM
# =====================================================

agendamentos = (
    db.query(Agendamento)
    .filter(
        Agendamento.data >= data_inicial,
        Agendamento.data <= data_final
    )
    .order_by(
        Agendamento.data,
        Agendamento.hora
    )
    .all()
)

dados = []

for agenda in agendamentos:

    dados.append(
        {
            "ID": agenda.id,
            "Data": agenda.data,
            "Hora": agenda.hora,
            "Cliente":
                agenda.cliente.nome
                if agenda.cliente
                else "",

            "Profissional":
                agenda.profissional.nome
                if agenda.profissional
                else "",

            "Serviço":
                agenda.servico.descricao
                if agenda.servico
                else "",

            "Status":
                agenda.status,

            "Valor":
                agenda.valor_servico
        }
    )

df = pd.DataFrame(dados)

st.subheader("📋 Agenda")

if not df.empty:

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "Nenhum agendamento encontrado."
    )

# =====================================================
# ALTERAÇÃO DE STATUS
# =====================================================

st.divider()

st.subheader("✏️ Alterar Status")

if agendamentos:

    agenda_id = st.selectbox(
        "Selecione o Agendamento",
        options=[a.id for a in agendamentos]
    )

    agenda = (
        db.query(Agendamento)
        .filter(
            Agendamento.id == agenda_id
        )
        .first()
    )

    novo_status = st.selectbox(
        "Novo Status",
        [
            "Agendado",
            "Confirmado",
            "Concluído",
            "Cancelado",
            "Faltou"
        ],
        index=[
            "Agendado",
            "Confirmado",
            "Concluído",
            "Cancelado",
            "Faltou"
        ].index(agenda.status)
    )

    if st.button(
        "Atualizar Status"
    ):

        try:

            agenda.status = novo_status

            db.commit()

            st.success(
                "Status atualizado."
            )

            st.rerun()

        except Exception as e:

            db.rollback()

            st.error(str(e))

# =====================================================
# CANCELAR AGENDAMENTO
# =====================================================

st.divider()

st.subheader(
    "🚫 Cancelar Agendamento"
)

if agendamentos:

    cancelar_id = st.selectbox(
        "Agendamento",
        options=[a.id for a in agendamentos],
        key="cancelar"
    )

    if st.button(
        "Cancelar"
    ):

        try:

            agenda = (
                db.query(Agendamento)
                .filter(
                    Agendamento.id == cancelar_id
                )
                .first()
            )

            agenda.status = "Cancelado"

            db.commit()

            st.success(
                "Agendamento cancelado."
            )

            st.rerun()

        except Exception as e:

            db.rollback()

            st.error(str(e))

db.close()
