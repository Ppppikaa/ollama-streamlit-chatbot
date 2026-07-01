from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_community.llms import Tongyi

# 创建一个内存记忆对象
memory = ConversationBufferMemory(return_messages=True)

def get_response(prompt, api_key):
    # 1. 初始化 Tongyi 模型，注意：旧版 LangChain 用的是 dashscope_api_key 参数
    model = Tongyi(
        model_name="qwen-max",  # 旧版用 model_name，不是 model
        dashscope_api_key=api_key  # 旧版必须用 dashscope_api_key，不是 api_key
    )
    chain = ConversationChain(llm=model, memory=memory)
    # 2. 调用方式：旧版 ConversationChain 用 predict 更稳定
    response = chain.predict(input=prompt)
    return response

if __name__ == "__main__":
    # 3. 修正函数调用格式
    print(get_response(
        prompt="请用python输出1-10",
        api_key="sk-2ef08ad494e5486c9ebc54d39578704c"
    ))