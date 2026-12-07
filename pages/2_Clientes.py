import streamlit as st
import pandas as pd
from datetime import date

from database.connection import SessionLocal
from database.models import Cliente

st.set_page_config(
    page_title="Clientes",
    layout="wide"
)

st.title("👥 Cadastro de Clientes")

db = SessionLocal()

# =====================================================
# CADASTRO
# =====================================================

with st.expander("➕ Novo Cliente", expanded=True):

    with st.form("form_novo_cliente"):

        nome = st.text_input("Nome Completo")

        telefone = st.text_input("Telefone")

        whatsapp = st.text_input("WhatsApp")

        email = st.text_input("E-mail")

        nascimento = st.date_input(
            "Data de Nascimento",
            value=date.today()
        )

        observacoes = st.text_area(
            "Observações"
        )

        ativo = st.checkbox(
            "Cliente Ativo",
            value=True
        )

        salvar = st.form_submit_button(
            "Salvar Cliente"
        )

        if salvar:

            if not nome.strip():

                st.error(
                    "Informe o nome do cliente."
                )

            else:

                try:

                    novo_cliente = Cliente(
                        nome=nome,
                        telefone=telefone,
                        whatsapp=whatsapp,
                        email=email,
                        nascimento=nascimento,
                        observacoes=observacoes,
                        ativo=ativo
                    )

                    db.add(novo_cliente)

                    db.commit()

                    st.success(
                        "Cliente cadastrado com sucesso."
                    )

                    st.rerun()

                except Exception as e:

                    db.rollback()

                    st.error(
                        f"Erro ao salvar: {e}"
                    )

# =====================================================
# PESQUISA
# =====================================================

st.divider()

filtro = st.text_input(
    "🔍 Pesquisar cliente"
)

query = db.query(Cliente)

if filtro:

    query = query.filter(
        Cliente.nome.ilike(
            f"%{filtro}%"
        )
    )

clientes = query.order_by(
    Cliente.nome
).all()

# =====================================================
# LISTAGEM
# =====================================================

st.subheader(
    "📋 Clientes Cadastrados"
)

dados = []

for cliente in clientes:

    dados.append(
        {
            "ID": cliente.id,
            "Nome": cliente.nome,
            "Telefone": cliente.telefone,
            "WhatsApp": cliente.whatsapp,
            "Email": cliente.email,
            "Ativo": "Sim" if cliente.ativo else "Não"
        }
    )

if dados:

    st.dataframe(
        pd.DataFrame(dados),
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "Nenhum cliente cadastrado."
    )

# =====================================================
# EDIÇÃO
# =====================================================

st.divider()

st.subheader(
    "✏️ Editar Cliente"
)

if clientes:

    cliente_id = st.selectbox(
        "Selecione o Cliente",
        options=[c.id for c in clientes],
        format_func=lambda x: next(
            c.nome
            for c in clientes
            if c.id == x
        )
    )

    cliente = db.query(
        Cliente
    ).filter(
        Cliente.id == cliente_id
    ).first()

    with st.form("editar_cliente"):

        nome_edit = st.text_input(
            "Nome",
            value=cliente.nome
        )

        telefone_edit = st.text_input(
            "Telefone",
            value=cliente.telefone or ""
        )

        whatsapp_edit = st.text_input(
            "WhatsApp",
            value=cliente.whatsapp or ""
        )

        email_edit = st.text_input(
            "Email",
            value=cliente.email or ""
        )

        observacoes_edit = st.text_area(
            "Observações",
            value=cliente.observacoes or ""
        )

        ativo_edit = st.checkbox(
            "Ativo",
            value=cliente.ativo
        )

        atualizar = st.form_
