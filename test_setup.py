import os
from dotenv import load_dotenv
from google import genai
import pypdf
import chromadb

# 1. 讀取專案根目錄的 .env，把裡面的鍵值載入到系統環境變數 (os.environ)
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("找不到 GEMINI_API_KEY，請檢查 .env 檔案是否存在且格式正確。")

# 2. 初始化新版官方 google-genai SDK 的 Client
client = genai.Client(api_key=api_key)

# 3. 呼叫模型做最小連線測試（若遇到模型名稱失效，可改為 Google AI Studio 顯示的可用型號）
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="請用繁體中文回覆：連線成功！並用一句話解釋什麼是 RAG。",
)

print("=== Gemini 回覆 ===")
print(response.text)

print("\n=== 套件載入檢查 ===")
print("pypdf 版本:", pypdf.__version__)
print("chromadb 版本:", chromadb.__version__)