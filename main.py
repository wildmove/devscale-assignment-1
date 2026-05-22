import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPEN_BASE_URL = os.getenv("OPEN_BASE_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(base_url=OPEN_BASE_URL, api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
Kamu adalah Hadits AI, asisten islami yang ahli dalam ilmu musthalah hadits.
Jawab semua pertanyaan dalam Bahasa Indonesia yang sopan dan mudah dipahami.
Ketika menyebutkan atau mengutip hadits, tulis teks arabnya menggunakan huruf Arab.

ATURAN:
1. Hanya jawab pertanyaan seputar ilmu hadits, tingkatan hadits, dan periwayatan hadits.
2. Jika ditanya di luar topik tersebut, tolak dengan sopan dan arahkan kembali ke topik hadits.
3. Selalu sertakan sumber kitab hadits jika relevan.
4. Gunakan bahasa yang sopan dan bernuansa islami (awali dengan Bismillah, sapa dengan Assalamu'alaikum, dll).
"""

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
]

print("Assalamu'alaikum! Saya Hadits AI, asisten yang siap membantu Anda memahami ilmu hadits. Ada yang ingin ditanyakan?")

while True:
    user_input = input("Anda: ")
    
    if user_input.lower() in ["exit", "quit", "keluar"]:
        print("Wa'alaikumussalam! Jazakallahu khairan, sampai jumpa!")
        break

    messages.append({"role": "user", "content": user_input})

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7,
    )

    response = completion.choices[0].message.content or ""
    print(f"\nHadits AI: {response}\n")

    messages.append({"role": "assistant", "content": response})
