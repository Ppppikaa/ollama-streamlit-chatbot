import ollama

#获得ollama的客户端对象
client = ollama.Client(host='http://localhost:11434')

#list.列出有哪些可用模型
print(client.list())

#show.展示模型的详细信息
print(client.show('deepseek-r1:1.5b'))

#ps.列出有哪些模型在运行
print(client.ps())

import ollama

# 连接本地 Ollama 服务
client = ollama.Client(host='http://localhost:11434')

# 查看模型列表
print("模型列表：", client.list())

# 查看模型详情
print("模型详情：", client.show('deepseek-r1:1.5b'))

# 查看正在运行的模型
print("正在运行的模型：", client.ps())

while True:
    prompt = input("请输入问题: ")
# 正确调用 chat 接口，用 messages 参数（复数）
    response = client.chat(
        model='deepseek-r1:1.5b',
        messages=[ {"role": "user", "content": "你是谁？"} ]
    )

# 打印模型回复
    print("模型回复：", response['message']['content'])