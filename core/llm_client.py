import os
import requests
from typing import Generator, Optional

class DeepSeekClient:
    def __init__(self, api_key: Optional[str] = None, model: str = "deepseek/deepseek-chat"):
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        self.model = model
        self.base_url = "https://api.deepseek.com/v1"

        if not self.api_key:
            raise ValueError("DeepSeek API Key 未设置，请在 .env 文件中配置 DEEPSEEK_API_KEY")

    def chat_completion(self, messages: list, stream: bool = False) -> dict | Generator:
        """ 调用 DeepSeek Chat Completion API """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": stream,
            "temperature": 0.7,
        }

        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload,
            stream=stream
        )

        if stream:
            return self._handle_stream(response)
        else:
            response.raise_for_status()
            return response.json()

    def _handle_stream(self, response) -> Generator:
        for line in response.iter_lines():
            if line:
                line = line.decode("utf-8")
                if line.startswith("data: "):
                    data = line[6:]
                    if data == "[DONE]":
                        break
                    yield data

# 方便测试的单例
if __name__ == "__main__":
    client = DeepSeekClient()
    messages = [{"role": "user", "content": "Hello"}]
    result = client.chat_completion(messages)
    print(result)