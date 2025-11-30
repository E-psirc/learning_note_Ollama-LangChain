import ollama

# 获得ollama的客户端对象
client = ollama.Client(host="http://localhost:11434")

# list，列出有哪些模型
print(client.list())

# show，展示模型的详细信息
print(client.show("deepseek-r1:1.5b"))

# ps，列出有哪些模型在运行中
print(client.ps())

while True:
    prompt = input("请输入问题：")
    # chat，和模型进行对话
    response = client.chat(
        model='deepseek-r1:1.5b',
        messages=[{'role': 'user', 'content': prompt}]
    )

    print(response['message']['content'])
