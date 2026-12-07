try:

    clientes = (
        db.query(Cliente)
        .filter(Cliente.ativo.is_(True))
        .order_by(Cliente.nome)
        .all()
    )

except Exception as e:

    st.exception(e)
    st.stop()
