import streamlit as st

from database.connection import Base
from database.connection import engine

import database.models

# ATENÇÃO:
# Use apenas durante desenvolvimento

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

st.set_page_config(
    page_title="BeautySchedule V10",
    layout="wide"
)

st.title("BeautySchedule V10")
