import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict

class SessionManager:
    def __init__(self, sessions_dir: Path):
        self.sessions_dir = sessions_dir
        self.sessions_dir.mkdir(exist_ok=True)

    def save_session(self, session_id: str, messages: List[Dict]):
        """ 保存会话到本地 """
        file_path = self.sessions_dir / f"{session_id}.json"
        data = {
            "session_id": session_id,
            "updated_at": datetime.now().isoformat(),
            "messages": messages
        }
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_session(self, session_id: str) -> List[Dict]:
        """ 加载会话 """
        file_path = self.sessions_dir / f"{session_id}.json"
        if not file_path.exists():
            return []
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("messages", [])

    def list_sessions(self) -> List[str]:
        """ 列出所有会话 ID """
        return [f.stem for f in self.sessions_dir.glob("*.json")]