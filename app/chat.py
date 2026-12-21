import asyncio

import streamlit as st

from agent.agent import agent

st.title("Чат с агентом магазина")

if 'history' not in st.session_state:

    st.session_state.history = []

for m in st.session_state.history:

    st.chat_message(m['role']).write(m['content'])

ut = st.chat_input('Напишите вопрос')

if ut:

    st.session_state.history.append({'role': 'user', 'content': ut})

    st.chat_message('user').write(ut)

    with st.spinner('Агент думает'):

        r = asyncio.run(agent.run(ut))

        a = r.output

    st.session_state.history.append({'role': "assistant", 'content': a})

    st.chat_message('assistant').write(a)
