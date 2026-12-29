import streamlit as st

from calculator import (
    TARGET,
    calc_receipt_comm,
    calc_total_receipt_comm,
    calc_total_sales_comm,
    calc_foreign_comm,
)

from translations import en, ru

LANGUAGES = {
    'English': en.TEXT,
    'Русский': ru.TEXT,
}

language = st.selectbox(
    'Language / Язык',
    options=LANGUAGES.keys()
)

text = LANGUAGES[language]

with st.form('sales_form'):
    # Your input widget here

    submitted = st.form_submit_button('Calculate')