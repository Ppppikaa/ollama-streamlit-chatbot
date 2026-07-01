import ollama
import streamlit as st

# ollama需要获取客户端
client = ollama.Client(host="http://localhost:11434")

# 初始化消息记录
if 'message' not in st.session_state:
    st.session_state['message'] = []

# 添加标题
st.title("皮卡助手")
# 添加分割线
st.divider()

# 用户输出问题
prompt = st.chat_input("请输入你的问题")

# 判断:如果用户输入了内容开始工作
if prompt:
    st.session_state['message'].append({"role": "user", "content": prompt})
    # 循环渲染全部历史消息
    for message in st.session_state['message']:
        st.chat_message(message['role']).markdown(message['content'])

    with st.spinner("AI思考中"):
        response = client.chat(
            model="deepseek-r1:1.5b",
            messages=[{"role": "user", "content": prompt}]
        )
        # 清洗deepseek-r1自带的思考标签
        raw_content = response['message']['content']
        clean_content = raw_content.replace("<思考>", "").replace("</思考>", "")

        st.session_state['message'].append({"role": "assistant", "content": clean_content})
        st.chat_message("assistant").markdown(clean_content)