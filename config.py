import os
from dotenv import load_dotenv

env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
load_dotenv(env_path)

GROQ_API_KEY = os.getenv('GROQ_API_KEY')   # ← THIS is the fix
GROQ_MODEL   = 'llama-3.3-70b-versatile'

print(f'DEBUG -> KEY LOADED: {GROQ_API_KEY is not None}')
print(f'DEBUG -> KEY PREVIEW: {GROQ_API_KEY[:10] if GROQ_API_KEY else "NONE"}')