import streamlit as st
import pandas as pd

from database.connection import SessionLocal
from database.models import Servico

st.set_page_config(
    page_title="Serviços",
    layout="wide"
)

st.title("💇 Cadastro de Serviços")

db = SessionLocal()

# =====================================================
# NOVO SERVIÇO
# =====================================================

with st.expander(
    "➕ Novo Serviço",
    expanded=True
):

    with st.form(
        "novo_servico"
    ):

        descricao = st.text_input(
            "Descrição"
        )

        categoria = st.selectbox(
            "Categoria",
            [
                "Cabelo",
                "Barba",
                "Estética",
                "Manicure",
                "Pedicure",
                "Massagem",
                "Outros",
            ]
        )

        valor = st.number_input(
            "Valor (R$)",
            min_value=0.0,
            value=0.0,
            step=5.0
        )

        duracao = st.number_input(
            "Duração (minutos)",
            min_value=5,
            value=30,
            step=5
        )

        ativo = st.checkbox(
            "Ativo",
            value=True
        )

        salvar = st.form_submit_button(
            "Salvar Serviço"
        )

        if salvar:

            if not descricao.strip():

                st.error(
                    "Informe a descrição."
                )

            else:

                try:

                    novo_servico = Servico(
                        descricao=descricao,
                        categoria=categoria,
                        valor=valor,
                        duracao=duracao,
                        ativo=ativo
                    )

                    db.add(
                        novo_servico
                    )

                    db.commit()

                    st.success(
                        "Serviço cadastrado com sucesso."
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
    "Pesquisar Serviço"
)

query = db.query(
    Servico
)

if filtro:

    query = query.filter(
        Servico.descricao.ilike(
            f"%{filtro}%"
        )
    )

servicos = query.order_by(
    Servico.descricao
).all()

# =====================================================
# LISTAGEM
# =====================================================

st.divider()

st.subheader(
    "📋 Serviços Cadastrados"
)

dados = []

for s in servicos:

    dados.append(
        {
            "ID": s.id,
            "Descrição": s.descricao,
            "Categoria": s.categoria,
            "Valor": f"R$ {s.valor:,.2f}",
            "Duração": f"{s.duracao} min",
            "Ativo": "Sim" if s.ativo else "Não",
        }
    )

df = pd.DataFrame(
    dados
)

if not df.empty:

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )

else:

    st.info(
        "Nenhum serviço cadastrado."
    )

# =====================================================
# EDITAR
# =====================================================

st.divider()

st.subheader(
    "✏️ Editar Serviço"
)

if servicos:

    servico_id = st.selectbox(
        "Selecione o Serviço",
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

    servico = db.query(
        Servico
    ).filter(
        Servico.id == servico_id
    ).first()

    with st.form(
        "editar_servico"
    ):

        descricao_edit = st.text_input(
            "Descrição",
            value=servico.descricao
        )

        categoria_edit = st.text_input(
            "Categoria",
            value=servico.categoria or ""
        )

        valor_edit = st.number_input(
            "Valor",
            value=float(
                servico.valor or 0
            )
        )

        duracao_edit = st.number_input(
            "Duração",
            min_value=5,
            value=int(
                servico.duracao or 30
            )
        )

        ativo_edit = st.checkbox(
            "Ativo",
            value=servico.ativo
        )

        atualizar = st.form_submit_button(
            "Atualizar Serviço"
        )

        if atualizar:

            try:

                servico.descricao = descricao_edit

                servico.categoria = categoria_edit

                servico.valor = valor_edit

                servico.duracao = duracao_edit

                servico.ativo = ativo_edit

                db.commit()

                st.success(
                    "Serviço atualizado."
                )

                st.rerun()

            except Exception as e:

                db.rollback()

                st.error(
                    str(e)
                )

# =====================================================
# EXCLUIR
# =====================================================

st.divider()

st.subheader(
    "🗑 Excluir Serviço"
)

if servicos:

    excluir_id = st.selectbox(
        "Serviço para excluir",
        options=[
            s.id
            for s in servicos
        ],
        key="excluir_servico",
        format_func=lambda x: next(
            s.descricao
            for s in servicos
            if s.id == x
        )
    )

    if st.button(
        "Excluir Serviço",
        type="secondary"
    ):

        try:

            servico = db.query(
                Servico
            ).filter(
                Servico.id == excluir_id
            ).first()

            if servico:

                db.delete(
                    servico
                )

                db.commit()

                st.success(
                    "Serviço removido."
                )

                st.rerun()

        except Exception as e:

            db.rollback()

            st.error(
                str(e)
            )

# =====================================================
# EXPORTAR CSV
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
        label="Exportar Serviços",
        data=csv,
        file_name="servicos.csv",
        mime="text/csv"
    )

db.close()
