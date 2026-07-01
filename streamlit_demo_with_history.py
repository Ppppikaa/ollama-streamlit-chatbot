import streamlit as st
import time

if 'count' not in st.session_state:
    st.session_state['count'] = 1

#给与一个标题
st.title("测试标题")

#分割线
st.divider()

#消息输入框
prompt = st.chat_input("请输入你的问题:")

