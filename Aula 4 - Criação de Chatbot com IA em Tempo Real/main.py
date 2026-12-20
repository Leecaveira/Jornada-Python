# titulo
# input do chat
# a cada mensagem enviada:
    # mostrar a mensagem que o usuario enviou no chat
    # enviar essa mensagem para a IA responder
    # aparece na tela a resposta da IA

# streamlit - frontend e backend

import os

import streamlit as st
from openai import OpenAI

# A chave NÃO fica no código: defina OPENAI_API_KEY no ambiente
# (ex.: `export OPENAI_API_KEY="..."` ou um arquivo .env carregado pelo seu shell).
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("Defina a variável de ambiente OPENAI_API_KEY para usar o chatbot.")
    st.stop()

modelo = OpenAI(api_key=api_key)
MODELO = os.getenv("OPENAI_MODEL", "gpt-4o")  # dá para trocar sem editar o código

st.title("ChatBot com IA")

# session_state = memoria do streamlit
if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []

# exibir o histórico de mensagens
for mensagem in st.session_state["lista_mensagens"]:
    st.chat_message(mensagem["role"]).write(mensagem["content"])

mensagem_usuario = st.chat_input("Escreva sua mensagem aqui")

if mensagem_usuario:
    # user -> ser humano
    # assistant -> inteligencia artificial
    st.chat_message("user").write(mensagem_usuario)
    st.session_state["lista_mensagens"].append({"role": "user", "content": mensagem_usuario})

    # resposta da IA (com tratamento de erro para não derrubar o app)
    try:
        resposta_modelo = modelo.chat.completions.create(
            messages=st.session_state["lista_mensagens"],
            model=MODELO,
        )
        resposta_ia = resposta_modelo.choices[0].message.content or ""
    except Exception as erro:
        st.error(f"Não consegui falar com a IA: {erro}")
        resposta_ia = ""

    # exibir a resposta da IA na tela
    if resposta_ia:
        st.chat_message("assistant").write(resposta_ia)
        st.session_state["lista_mensagens"].append({"role": "assistant", "content": resposta_ia})
