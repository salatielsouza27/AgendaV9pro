import streamlit as st
import pandas as pd

from database.connection import SessionLocal
from database.models import Cliente

st.title("👥 Clientes")

db = SessionLocal()

# ==========================================
# CADASTRO
# ==========================================

with st.expander(
    "Novo Cliente",
    expanded=True
):

    with st.form("form_cliente"):

        nome = st.text_input("Nome")

        telefone = st.text_input("Telefone")

        email = st.text_input("E-mail")

        ativo = st.checkbox(
            "Ativo",
            value=True
        )

        salvar = st.form_submit_button(
            "Salvar"
        )

        if salvar:

            try:

                cliente = Cliente(
                    nome=nome,
                    telefone=telefone,
                    email=email,
                    ativo=ativo
                )

                db.add(cliente)

                db.commit()

                st.success(
                    "Cliente cadastrado."
                )

                st.rerun()

            except Exception as erro:

                db.rollback()

                st.error(
                    str(erro)
                )

# ==========================================
# LISTAGEM
# ==========================================

clientes = (
    db.query(Cliente)
    .order_by(Cliente.nome)
    .all()
)

dados = []

for c in clientes:

    dados.append(
        {
            "ID": c.id,
            "Nome": c.nome,
            "Telefone": c.telefone,
            "Email": c.email,
            "Ativo":
                "Sim"
                if c.ativo
                else "Não"
        }
    )

df = pd.DataFrame(
    dados
)

st.subheader(
    "Clientes Cadastrados"
)

if not df.empty:

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "Nenhum cliente cadastrado."
    )

# ==========================================
# EDIÇÃO
# ==========================================

if clientes:

    st.subheader(
        "Editar Cliente"
    )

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

    cliente = (
        db.query(Cliente)
        .filter(
            Cliente.id == cliente_id
        )
        .first()
    )

    with st.form(
        "editar_cliente"
    ):

        nome_edit = st.text_input(
            "Nome",
            value=cliente.nome
        )

        telefone_edit = st.text_input(
            "Telefone",
            value=cliente.telefone or ""
        )

        email_edit = st.text_input(
            "Email",
            value=cliente.email or ""
        )

        ativo_edit = st.checkbox(
            "Ativo",
            value=cliente.ativo
        )

        atualizar = st.form_submit_button(
            "Atualizar"
        )

        if atualizar:

            try:

                cliente.nome = nome_edit

                cliente.telefone = telefone_edit

                cliente.email = email_edit

                cliente.ativo = ativo_edit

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

# ==========================================
# EXCLUSÃO
# ==========================================

if clientes:

    st.subheader(
        "Excluir Cliente"
    )

    excluir_id = st.selectbox(
        "Cliente para excluir",
        options=[
            c.id
            for c in clientes
        ],
        key="delete_cliente"
    )

    if st.button(
        "Excluir"
    ):

        try:

            cliente = (
                db.query(Cliente)
                .filter(
                    Cliente.id ==
                    excluir_id
                )
                .first()
            )

            db.delete(cliente)

            db.commit()

            st.success(
                "Cliente removido."
            )

            st.rerun()

        except Exception as erro:

            db.rollback()

            st.error(
                str(erro)
            )

db.close()
