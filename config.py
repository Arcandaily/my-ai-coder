from pydantic import BaseModel
from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

class Config(BaseModel):
    # DeepSeek 配置
    deepseek_api_key: str = os.getenv("DEEPSEEK_API_KEY", "")
    deepseek_model: str = "deepseek/deepseek-chat"

    # 项目配置
    data_dir: Path = Path("data")
    sessions_dir: Path = data_dir / "sessions"

    # Aider 相关配置
    aider_model: str = "deepseek/deepseek-chat"

config = Config()

# 确保数据目录存在
config.data_dir.mkdir(exist_ok=True)
config.sessions_dir.mkdir(exist_ok=True)