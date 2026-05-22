import os
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPEN_BASE_URL = os.getenv("OPEN_BASE_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(base_url=OPEN_BASE_URL, api_key=OPENAI_API_KEY)

class DataExtract(BaseModel):
    nama_tingkatan: str
    definisi: str
    syarat: list[str]
    contoh_kitab: list[str]
    jenis_periwayatan: str        # Mutawatir / Ahad
    penjelasan_periwayatan: str   # Penjelasan singkat jenis periwayatannya  # Penjelasan singkat jenis kuantitasnya

def generate_topic(prompt: str) -> str:
    """Generate artikel tentang tingkatan hadits"""
    print("Generating topic...")
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Kamu adalah penulis artikel islami. Tulis artikel singkat 2-3 paragraf berdasarkan prompt pengguna. Sertakan pembahasan tentang kualitas hadits (shahih, hasan, dhaif) dan periwayatan hadits (mutawatir dan ahad)."},
            {"role": "user", "content": prompt}
        ],
    )
    return completion.choices[0].message.content or ""


def summarize_text(text: str) -> str:
    """Summarize teks artikel hadits."""
    print("Summarizing text...")
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Kamu adalah asisten islami. Rangkum teks berikut menjadi 2-3 kalimat yang padat dan jelas.",
            },
            {"role": "user", "content": text},
        ],
    )
    return completion.choices[0].message.content or ""


def extract_data(text: str) -> DataExtract:
    """Ekstrak data terstruktur dari teks."""
    print("Extracting data...")
    completion = client.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Ekstrak informasi terstruktur tentang tingkatan hadits dari teks berikut.",
            },
            {"role": "user", "content": text},
        ],
        response_format=DataExtract,
    )
    return completion.choices[0].message.parsed


if __name__ == "__main__":
    prompt = "Tuliskan artikel singkat tentang tingkatan hadits berdasarkan kualitas dan periwayatannya dalam ilmu musthalah hadits."

    generated_text = generate_topic(prompt)
    print("\n--- GENERATED TEXT ---")
    print(generated_text)

    summary = summarize_text(generated_text)
    print("\n--- SUMMARY ---")
    print(summary)

    extracted = extract_data(summary)
    print("\n--- EXTRACTED DATA ---")
    print(f"Nama Tingkatan : {extracted.nama_tingkatan}")
    print(f"Definisi       : {extracted.definisi}")
    print(f"Syarat         : {extracted.syarat}")
    print(f"Jenis Periwayatan      : {extracted.jenis_periwayatan}")
    print(f"Penjelasan Periwayatan : {extracted.penjelasan_periwayatan}")
    print(f"Contoh Kitab   : {extracted.contoh_kitab}")


