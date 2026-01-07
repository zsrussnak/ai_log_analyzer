from dotenv import load_dotenv
import os

# Betölti a .env fájlt
load_dotenv()

print(os.getenv("OPENAI_API_KEY"))
"""

**Ellenőrizd a .env fájlt:**

A `.env` fájlnak ugyanabban a mappában kell lennie, ahol a Python script van, és így kell kinéznie:
"""
# OPENAI_API_KEY = sk - proj - xxxxxxxxxxxxxxxxxxxxxxxx
