from baca_catatan import baca_potongan
from dotenv import load_dotenv
import os
from google import genai
from baca_cv import baca_cv

semua = baca_potongan("catatan_project.txt")
potongan_cv = baca_cv("cv.txt")
semua = semua + potongan_cv
print(len(semua))
for i, m in enumerate(semua):
    print(i, len(m))

load_dotenv()
API = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API)

hasil = client.models.embed_content(
    model="gemini-embedding-001",
    contents = semua
)
for i, e in enumerate(hasil.embeddings):
    print(i, len(e.values))
def kemiripan(a, b):
    total = 0

    for p, q in zip(a,b):
        total += p * q
    return total

a = hasil.embeddings[0].values
b = hasil.embeddings[1].values
print(kemiripan(a,b))

def cari_terbaik(q, embeddings):
    skor = []
    for a in embeddings:
        nilai_kemiripan = kemiripan(q, a.values)
        skor.append(nilai_kemiripan)
    return skor.index(max(skor))
def cari_top3(q, embeddings):
    skor = []
    for a in embeddings:
        nilai_kemiripan = kemiripan(q, a.values)
        skor.append(nilai_kemiripan)
    urut = sorted(range(len(skor)), key = lambda i:skor[i], reverse=True)
    return urut[:3]

while True:   
    pertanyaan = input("Tanya: ")
    
    if pertanyaan == "keluar":
        break
    
    hasil_q = client.models.embed_content(
        model="gemini-embedding-001",
        contents = pertanyaan
    )
    q = hasil_q.embeddings[0].values
    
    print(cari_top3(q, hasil.embeddings))
    idx = cari_top3(q, hasil.embeddings)
    temp = []
    for n in idx:
        
        temp.append(semua[n])
    
    teks_terbaik = "\n\n".join(temp)
    print(teks_terbaik[:50])

    prompt = f"""Jawab pertanyaan hanya berdasarkan konteks di bawah
            Konteks: {teks_terbaik}
            Pertanyaan: {pertanyaan}
            """
    print(len(prompt))

    jawaban = client.models.generate_content(
        model="gemini-3.5-flash",
        contents = prompt
    )
    print(jawaban.text)