import streamlit as st

st.title("Gerador de dimas gratis")
nome = st.text_input('Nome Completo: ')
ema = st.text_input('Gmail: ')
senha = st.text_input('Senha: ')
dima1 = st.number_input('Numero de dimas até 50: ')

dima = st.button('Enviar dimas: ')

if dima1 < 51 and dima == True:
    with open("otarios1.csv", "a") as arquivo:
        arquivo.write(f"{nome}, {ema}, {senha}\n")
        st.success("Aguarde 3 dias")

