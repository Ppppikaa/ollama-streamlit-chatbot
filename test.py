import ollama
import streamlit

print(f"ollama当前可用的模型有:{ollama.list()}")
