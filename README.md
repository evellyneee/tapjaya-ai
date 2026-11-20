
# TAP JAYA AI Recommendation

Sistem rekomendasi menu TAP JAYA menggunakan Python.

## Teknologi

- Python
- FastAPI
- Scikit-learn

## Metode

Content-Based Filtering menggunakan TF-IDF
dan Cosine Similarity.

## Fitur

1. Rekomendasi berdasarkan kategori.
2. Rekomendasi berdasarkan selera.
3. Rekomendasi berdasarkan budget.
4. Filter produk yang tersedia.
5. Menampilkan alasan rekomendasi.

## Instalasi

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Menjalankan AI

```bash
python -m uvicorn app.main:app --reload --port 8000
```

## Dokumentasi API

http://127.0.0.1:8000/docs

## Endpoint

GET /

POST /recommendations

## Arsitektur Integrasi

Flutter Mobile
→ Backend Node.js
→ AI Python
→ Backend Node.js
→ Flutter Mobile

## Catatan

Versi awal menggunakan data produk yang dikirim melalui
request API untuk menguji algoritma.

Saat integrasi, produk harus diambil oleh backend
utama dari database TAP JAYA.
