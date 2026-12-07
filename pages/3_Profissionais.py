import streamlit as st
import pandas as pd

from database.connection import SessionLocal
from database.models import Profissional

st.set_page_config(
    page_title="Profissionais",
    layout="wide"
)

st.title("👨‍💼 Cadastro de Profissionais")

db = SessionLocal()

# =====================================================
# NOVO PROFISSIONAL
# =====================================================

with st.expander(
    "➕ Novo Profissional",
    expanded=True
):

    with st.form("novo_profissional"):

        nome = st.text_input(
            "Nome"
        )

        telefone = st.text_input(
            "Telefone"
        )

        especialidade = st.text_input(
            "Especialidade"
        )

        comissao = st.number_input(
            "Comissão (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            step=1.0
        )

        ativo = st.checkbox(
            "Ativo",
            value=True
        )

        salvar = st.form_submit_button(
            "Salvar Profissional"
        )

        if salvar:

            if not nome.strip():

                st.error(
                    "Informe o nome do profissional."
                )

            else:

                try:

                    novo_profissional = Profissional(
                        nome=nome,
                        telefone=telefone,
                        especialidade=especialidade,
                        comissao=comissao,
                        ativo=ativo
                    )

                    db.add(
                        novo_profissional
                    )

                    db.commit()

                    st.success(
                        "Profissional cadastrado com sucesso."
                    )

                    st.rerun()

                except Exception as e:

                    db.rollback()

                    st.error(
                        f"Erro: {e}"
                    )

# =====================================================
# PESQUISA
# =====================================================

st.divider()

st.subheader(
    "🔍 Pesquisa"
)

filtro = st.text_input(
    "Pesquisar profissional"
)

query = db.query(
    Profissional
)

if filtro:

    query = query.filter(
        Profissional.nome.ilike(
            f"%{filtro}%"
        )
    )

profissionais = query.order_by(
    Profissional.nome
).all()

# =====================================================
# LISTAGEM
# =====================================================

st.divider()

st.subheader(
    "📋 Profissionais Cadastrados"
)

dados = []

for p in profissionais:

    dados.append(
        {
            "ID": p.id,
            "Nome": p.nome,
            "Telefone": p.telefone,
            "Especialidade": p.especialidade,
            "Comissão %": p.comissao,
            "Ativo": "Sim" if p.ativo else "Não"
        }
    )

df = pd.DataFrame(
    dados
)

if not df.empty:

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "Nenhum profissional cadastrado."
    )

# =====================================================
# EDITAR PROFISSIONAL
# =====================================================

st.divider()

st.subheader(
    "✏️ Editar Profissional"
)

if profissionais:

    profissional_id = st.selectbox(
        "Selecione o Profissional",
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

    profissional = db.query(
        Profissional
    ).filter(
        Profissional.id == profissional_id
    ).first()

    with st.form(
        "editar_profissional"
    ):

        nome_edit = st.text_input(
            "Nome",
            value=profissional.nome
        )

        telefone_edit = st.text_input(
            "Telefone",
            value=profissional.telefone or ""
        )

        especialidade_edit = st.text_input(
            "Especialidade",
            value=profissional.especialidade or ""
        )

        comissao_edit = st.number_input(
            "Comissão (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(
                profissional.comissao or 0
            )
        )

        ativo_edit = st.checkbox(
            "Ativo",
            value=profissional.ativo
        )

        atualizar = st.form_submit_button(
            "Atualizar Profissional"
        )

        if atualizar:

            try:

                profissional.nome = nome_edit

                profissional.telefone = telefone_edit

                profissional.especialidade = especialidade_edit

                profissional.comissao = comissao_edit

                profissional.ativo = ativo_edit

                db.commit()

                st.success(
                    "Profissional atualizado."
                )

                st.rerun()

            except Exception as e:

                db.rollback()

                st.error(
                    f"Erro: {e}"
                )

# =====================================================
# EXCLUIR PROFISSIONAL
# =====================================================

st.divider()

st.subheader(
    "🗑 Excluir Profissional"
)

if profissionais:

    excluir_id = st.selectbox(
        "Selecione o Profissional",
        options=[
            p.id
            for p in profissionais
        ],
        key="excluir_profissional",
        format_func=lambda x: next(
            p.nome
            for p in profissionais
            if p.id == x
        )
    )

    if st.button(
        "Excluir Profissional",
        type="secondary"
    ):

        try:

            profissional = db.query(
                Profissional
            ).filter(
                Profissional.id == excluir_id
            ).first()

            if profissional:

                db.delete(
                    profissional
                )

                db.commit()

                st.success(
                    "Profissional removido."
                )

                st.rerun()

        except Exception as e:

            db.rollback()

            st.error(
                f"Erro: {e}"
            )

# =====================================================
# EXPORTAÇÃO
# =====================================================

st.divider()

st.subheader(
    "📥 Exportação"
)

if not df.empty:

    csv = df.to_csv(
        index=False
    ).encode(
        "utf-8"
    )

    st.download_button(
        label="Exportar Profissionais",
        data=csv,
        file_name="profissionais.csv",
        mime="text/csv"
    )

db.close()
