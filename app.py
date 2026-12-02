import streamlit as st
# Подключаем функцию  файла extensions.py
from extensions import extension, NAME 

st.set_page_config(page_title="Геоинформационный сервис", layout="wide")

st.title("Геоинформационный сервис")
st.write(f"Демонстрация работы функции: **{NAME}**")

st.success("Приложение успешно запущено! Белый экран побежден.")

if st.button("Проверить работу сервиса"):
    st.info("Сервис готов к работе. Здесь будет производиться расчет.")
