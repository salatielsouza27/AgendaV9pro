import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import date, timedelta

from database.connection import SessionLocal

from database.models import (
    Cliente,
    Profissional,
    Servico,
    Agendamento,
    MovimentoFinanceiro
)

st.set_page_config(
    page_title="Dashboard Executivo",
    layout="wide"
)

st.title("📊 Dashboard Executivo")

db = SessionLocal()

# =====================================================
# DATAS
# =====================================================

hoje = date.today()

inicio_semana = hoje - timedelta(
    days=hoje.weekday()
)

fim_semana = inicio_semana + timedelta(
    days=6
)

# =====================================================
# KPIS
# =====================================================

clientes = db.query(
    Cliente
).filter(
    Cliente.ativo == True
).count()

profissionais = db.query(
    Profissional
).filter(
    Profissional.ativo == True
).count()

servicos = db.query(
    Servico
).filter(
    Servico.ativo == True
).count()

agenda_hoje = db.query(
    Agendamento
).filter(
    Agendamento.data == hoje
).count()

agenda_semana = db.query(
    Agendamento
).filter(
    Agendamento.data >= inicio_semana,
    Agendamento.data <= fim_semana
).count()

# =====================================================
# RECEITA PREVISTA
# =====================================================

receita_prevista = 0

agendamentos = db.query(
    Agendamento
).filter(
    Agendamento.status.in_(
        [
            "Agendado",
            "Confirmado",
            "Concluído"
        ]
    )
).all()

for agenda in agendamentos:

    if agenda.servico:

        receita_prevista += (
            agenda.servico.valor or 0
        )

# =====================================================
# RECEITA REALIZADA
# =====================================================

movimentos = db.query(
    MovimentoFinanceiro
).all()

receita_realizada = sum(
    m.valor
    for m in movimentos
    if m.tipo == "Receita"
)

# =====================================================
# KPIS
# =====================================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Clientes",
        clientes
    )

with col2:

    st.metric(
        "Profissionais",
        profissionais
    )

with col3:

    st.metric(
        "Serviços",
        servicos
    )

with col4:

    st.metric(
        "Agenda Hoje",
        agenda_hoje
    )

col5, col6 = st.columns(2)

with col5:

    st.metric(
        "Agenda Semana",
        agenda_semana
    )

with col6:

    st.metric(
        "Receita Prevista",
        f"R$ {receita_prevista:,.2f}"
    )

st.metric(
    "Receita Realizada",
    f"R$ {receita_realizada:,.2f}"
)

# =====================================================
# AGENDA DE HOJE
# =====================================================

st.divider()

st.subheader(
    "📅 Agenda de Hoje"
)

agenda_hoje_lista = db.query(
    Agendamento
).filter(
    Agendamento.data == hoje
).all()

dados_agenda = []

for agenda in agenda_hoje_lista:

    dados_agenda.append(
        {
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
                agenda.status
        }
    )

df_agenda = pd.DataFrame(
    dados_agenda
)

if not df_agenda.empty:

    st.dataframe(
        df_agenda,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "Sem agendamentos hoje."
    )

# =====================================================
# SERVIÇOS MAIS AGENDADOS
# =====================================================

st.divider()

st.subheader(
    "📈 Serviços Mais Agendados"
)

servicos_lista = []

for servico in db.query(
    Servico
).all():

    qtd = db.query(
        Agendamento
    ).filter(
        Agendamento.servico_id ==
        servico.id
    ).count()

    servicos_lista.append(
        {
            "Serviço":
                servico.descricao,

            "Quantidade":
                qtd
        }
    )

df_servicos = pd.DataFrame(
    servicos_lista
)

if not df_servicos.empty:

    fig = px.bar(
        df_servicos,
        x="Serviço",
        y="Quantidade",
        color="Quantidade",
        title="Serviços Mais Agendados"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# PROFISSIONAIS MAIS ATIVOS
# =====================================================

st.divider()

st.subheader(
    "🏆 Profissionais Mais Ativos"
)

profissionais_lista = []

for profissional in db.query(
    Profissional
).all():

    qtd = db.query(
        Agendamento
    ).filter(
        Agendamento.profissional_id ==
        profissional.id
    ).count()

    profissionais_lista.append(
        {
            "Profissional":
                profissional.nome,

            "Quantidade":
                qtd
        }
    )

df_profissionais = pd.DataFrame(
    profissionais_lista
)

if not df_profissionais.empty:

    fig2 = px.pie(
        df_profissionais,
        names="Profissional",
        values="Quantidade",
        hole=0.45,
        title="Participação dos Profissionais"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# =====================================================
# STATUS DOS AGENDAMENTOS
# =====================================================

st.divider()

st.subheader(
    "📌 Status dos Agendamentos"
)

status_lista = []

for status in [
    "Agendado",
    "Confirmado",
    "Concluído",
    "Cancelado",
    "Faltou"
]:

    total = db.query(
        Agendamento
    ).filter(
        Agendamento.status ==
        status
    ).count()

    status_lista.append(
        {
            "Status": status,
            "Quantidade": total
        }
    )

df_status = pd.DataFrame(
    status_lista
)

fig3 = px.bar(
    df_status,
    x="Status",
    y="Quantidade",
    color="Status"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# =====================================================
# FINANCEIRO
# =====================================================

st.divider()

st.subheader(
    "💰 Financeiro"
)

financeiro = []

for mov in movimentos:

    financeiro.append(
        {
            "Data":
                mov.data_movimento,

            "Descrição":
                mov.descricao,

            "Valor":
                mov.valor,

            "Tipo":
                mov.tipo
        }
    )

df_financeiro = pd.DataFrame(
    financeiro
)

if not df_financeiro.empty:

    st.dataframe(
        df_financeiro,
        use_container_width=True,
        hide_index=True
    )

    fig4 = px.line(
        df_financeiro,
        x="Data",
        y="Valor",
        color="Tipo",
        markers=True,
        title="Movimentação Financeira"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

else:

    st.info(
        "Sem movimentação financeira."
    )

db.close()
