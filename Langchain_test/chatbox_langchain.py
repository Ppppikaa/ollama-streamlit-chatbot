from langchain_utill import get_response
import streamlit as st

#初始化消息记录
if 'message' not in st.session_state:
    st.session_state['message'] = []

#添加标题
st.title("PIKA ASSISTANT")
#添加分割线
st.divider()

#用户输出问题
prompt = st.chat_input("请输入你的问题")

#判断:如果用户输入了内容开始工作
if prompt:
    st.session_state['message'].append({"role":"user","content":prompt})
    #for循环将历史消息全部输出进消息容器内
    for message in st.session_state['message']:
        st.chat_message(message['role']).markdown(message['content'])

    with st.spinner("AI思考中"):
        response = get_response(prompt,api_key="sk-2ef08ad494e5486c9ebc54d39578704c")
        st.session_state['message'].append({"role":"assistant","content":response})

        st.chat_message("assistant").markdown(response)
