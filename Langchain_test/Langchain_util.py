from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_community.llms import Tongyi

#创建一个内存记忆对象
memory = ConversationBufferMemory(return_messages=True)

def get_response(prompt,api_key):
    model = Tongyi(model_name = "qwen-max",dash_api_key = api_key)
    chain = ConversationChain(llm=model, memory=memory)
    response = chain.invoke({"input":prompt})
    return response["response"]

if __name__ == "__main__":
    print(get_response(prompt="请用python输出1-10",api_key="sk-2ef08ad494e5486c9ebc54d39578704c"))