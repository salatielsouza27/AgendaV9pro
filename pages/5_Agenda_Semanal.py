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

db = SessionLocal()
