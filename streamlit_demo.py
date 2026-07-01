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

#消息容器
if prompt:
    # user\assistant
    st.chat_message("user").markdown(prompt)

    #AI的回答
    with st.spinner("思考中..."):
        time.sleep(1)
        st.chat_message("assistant").markdown(f"我不会:{st.session_state['count']}")
        st.session_state['count'] = st.session_state['count'] + 1