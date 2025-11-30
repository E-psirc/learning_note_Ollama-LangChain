import time
import streamlit as st

if "count" not in st.session_state:
    st.session_state["count"] = 1
if "message" not in st.session_state:
    st.session_state["message"] = []

#给与一个标题
st.title("测试标题")

#分割线
st.divider()

#消息输入框
prompt = st.chat_input("请输入你的问题：")

# 1.角色 2.消息 [{“role":"user/assistant", "content":"xxx"},{“role":"user/assistant", "content":"xxx"}]
if prompt:
    st.session_state["message"].append({"role":"user","content":prompt})
    for message in st.session_state["message"]:
        st.chat_message(message["role"]).markdown(message["content"])

    with st.spinner("思考中。。。"):
        time.sleep(2)
        response = f"我不会:{st.session_state['count']}"
        #ai回答记录到历史记录
        st.session_state["message"].append({"role":"assistant","content":response})
        #count+1
        st.session_state["count"] += 1
        #ai回答渲染
        st.chat_message("assistant").markdown(response)

