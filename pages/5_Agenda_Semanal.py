import streamlit as st
import pandas as pd

from datetime import date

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

try:

    clientes = db.query(
        Cliente
    ).all()

    profissionais = db.query(
        Profissional
    ).all()

    servicos = db.query(
        Servico
    ).all()

except Exception as erro:

    st.error(
        f"Erro ao carregar dados: {erro}"
    )

    st.stop()

# =====================================================
# VERIFICA CADASTROS
# =====================================================

if len(clientes) == 0:

    st.warning(
        "Nenhum cliente cadastrado."
    )

if len(profissionais) == 0:

    st.warning(
        "Nenhum profissional cadastrado."
    )

if len(servicos) == 0:

    st.warning(
        "Nenhum serviço cadastrado."
    )

if (
    len(clientes) == 0
    or len(profissionais) == 0
    or len(servicos) == 0
):

    st.stop()

# =====================================================
# NOVO AGENDAMENTO
# =====================================================

st.subheader(
    "➕ Novo Agendamento"
)

with st.form(
    "novo_agendamento"
):

    cliente_id = st.selectbox(
        "Cliente",
        options=[
            c.id
            for c in clientes
        ],
        format_func=lambda x:
        next(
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
        format_func=lambda x:
        next(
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
        format_func=lambda x:
        next(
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

        try:

            servico = (
                db.query(
                    Servico
                )
                .filter(
                    Servico.id == servico_id
                )
                .first()
            )

            novo_agendamento = Agendamento(
                cliente_id=cliente_id,
                profissional_id=profissional_id,
                servico_id=servico_id,
                data=data_agenda,
                hora=hora_agenda,
                status=status,
                observacao=observacao,
                valor_servico=servico.valor
            )

            db.add(
                novo_agendamento
            )

            db.commit()

            st.success(
                "Agendamento criado."
            )

            st.rerun()

        except Exception as erro:

            db.rollback()

            st.error(
                f"Erro ao salvar: {erro}"
            )

# =====================================================
# LISTAGEM
# =====================================================

st.divider()

st.subheader(
    "📋 Agendamentos"
)

try:

    agendamentos = (
        db.query(
            Agendamento
        )
        .order_by(
            Agendamento.data
        )
        .all()
    )

    dados = []

    for item in agendamentos:

        cliente = (
            item.cliente.nome
            if item.cliente
            else ""
        )

        profissional = (
            item.profissional.nome
            if item.profissional
            else ""
        )

        servico = (
            item.servico.descricao
            if item.servico
            else ""
        )

        dados.append(
            {
                "ID": item.id,
                "Data": item.data,
                "Hora": item.hora,
                "Cliente": cliente,
                "Profissional": profissional,
                "Serviço": servico,
                "Status": item.status,
                "Valor": item.valor_servico
            }
        )

    df = pd.DataFrame(
        dados
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

except Exception as erro:

    st.error(
        f"Erro na listagem: {erro}"
    )

# =====================================================
# ALTERAÇÃO DE STATUS
# =====================================================

st.divider()

st.subheader(
    "✏️ Atualizar Status"
)

if "agendamentos" in locals():

    if len(agendamentos) > 0:

        agenda_id = st.selectbox(
            "Agendamento",
            [
                a.id
                for a in agendamentos
            ]
        )

        agenda = (
            db.query(
                Agendamento
            )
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
            ]
        )

        if st.button(
            "Atualizar"
        ):

            try:

                agenda.status = novo_status

                db.commit()

                st.success(
                    "Atualizado."
                )

                st.rerun()

            except Exception as erro:

                db.rollback()

                st.error(
                    str(erro)
                )

db.close()
