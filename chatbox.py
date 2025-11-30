import ollama
import streamlit as st

# ollama 获取客户端
client = ollama.Client(host="http://localhost:11434")

# 初始化消息记录
if 'message' not in st.session_state:
    st.session_state['message'] = []

#添加标题
st.title("聊天机器人")
#添加分割线
st.divider()

#用户输入问题
prompt = st.chat_input("请输入你的问题")

if prompt:
    st.session_state['message'].append({'role':'user','content':prompt})
    for message in st.session_state['message']:
        st.chat_message(message['role']).markdown(message['content'])

    with st.spinner("思考中。。。"):
        response = client.chat(model='deepseek-r1:1.5b',
                    messages=[{'role': 'user', 'content': prompt}])
        st.session_state['message'].append({'role':'assistant','content':response['message']['content']})
        st.chat_message("assistant").markdown(response['message']['content'])

