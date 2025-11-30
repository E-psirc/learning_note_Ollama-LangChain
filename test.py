import ollama
import streamlit

print(f"Ollama 当前可用的模型有：{ollama.list()}")
print(f"streamlit的版本是{streamlit.__version__}")