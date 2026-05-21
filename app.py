import streamlit as st
from pathlib import Path
from config import config

st.set_page_config(page_title="My AI Coder", layout="wide")

st.title("🤖 My AI Coder")
st.caption("本地优先 · Aider + DeepSeek 驱动的个人编程助手（原型）")

# 侧边栏
with st.sidebar:
    st.header("设置")
    project_path = st.text_input("项目路径", value=str(Path.cwd()))
    st.write("当前模型：", config.deepseek_model)

    if st.button("初始化项目"):
        st.success(f"项目路径已设置: {project_path}")

st.markdown("---")
st.info("当前为原型阶段，核心功能正在开发中...")

# 简单聊天占位
st.subheader("聊天区域（开发中）")
user_input = st.chat_input("输入你的需求...")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    with st.chat_message("assistant"):
        st.write("（此处将接入 Aider + DeepSeek）")