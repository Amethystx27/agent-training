import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. 加载 .env 文件
load_dotenv()

# 2. 从环境变量中读取，如果读不到提供一个默认 URL
base_url = os.getenv("LLM_BASE_URL", "http://43.142.146.132:8000/v1")
api_key = os.getenv("LLM_API_KEY")

if not api_key:
    raise ValueError("错误：未找到 LLM_API_KEY，请检查 .env 文件是否配置正确。")

client = OpenAI(
    base_url=base_url,
    api_key=api_key,
)

for m in client.models.list().data:
    print(m.id)