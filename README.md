# Working with Text Data – Tokenisasi & Text Embedding

Tugas individu NLP Week 3: membangun pipeline pemrosesan teks dari awal, mulai dari pengumpulan korpus hingga analisis embedding.

## Dikerjakan oleh:
Nama: Kenneth William Gunawan
NIM: 2310101008
GitHub Link: https://github.com/kenwillg/Sanskrit-Tokenization-Text-Embedding

## Corpus

- **Bahasa**: Sanskrit (Romanized/IAST transliteration)
- **Sumber**: Āṅgirasasmṛti — teks dharmaśāstra klasik, edisi A. N. Krishna Aiyangar (Madras, 1953, The Adyar Library Series 84). Data entry oleh Oliver Hellwig.
- **Ukuran**: ~2.500+ baris, 20.000+ kata

## Pipeline

### 1. Corpus Collection ✅
- File: `raw_corpus.txt`
- Korpus teks mentah Āṅgirasasmṛti dalam transliterasi IAST
- Sumber: https://github.com/OliverHellwig/sanskrit/blob/master/corpus/GRETIL/sa_AGgirasasmRti.txt

### 2. Text Cleaning ✅
- Script: `clean_corpus.py`
- Output: `cleaned_corpus.txt`
- Proses:
  - Normalize line endings
  - Hapus baris metadata (baris diawali `#`)
  - Hapus header seksi (baris diawali `||`)
  - Hapus referensi ayat (`// Ang_...`)
  - Hapus penanda akhir ayat (`/` dan `//`)
  - Hapus tanda kutip
  - Normalize punctuation & whitespace
  - Collapse blank lines & deduplikasi baris berurutan
  - Lowercase semua teks (diacritics Sanskrit dipertahankan)

### 3. Custom Tokenizer ✅
- File: `tokenizer.py`
- Word-level tokenizer (custom, tanpa library siap pakai)
- Punctuation dipisah sebagai token tersendiri
- Setiap baris dibungkus `<BOS>` dan `<EOS>`
- Fungsi: `tokenize()`, `encode()`, `decode()`

### 4. Vocabulary & Token ID Mapping ✅
- File: `vocab.json` — mapping token → ID
- File: `encoded_tokens.csv` — seluruh baris ter-encode
- Special tokens: `<PAD>`, `<UNK>`, `<BOS>`, `<EOS>`
- Vocab diurutkan berdasarkan frekuensi (descending)

### 5. Embedding ✅
- Script: `embedding.py`
- Output: `embedding.npy`, `embedding_meta.json`
- Metode: Co-occurrence matrix → PPMI → SVD (50 dimensi)
- Context window: 4

### 6. Analysis ✅
- File: `analysis.ipynb`
- Pipeline terpadu: cleaning → tokenizer → vocab → embedding → analisis
- Visualisasi: Top-20 chart, Zipf's Law, SVD decay, similarity heatmap, PCA 2D, t-SNE 2D
- Ringkasan statistik lengkap

## Deliverables

| File | Status |
|---|---|
| `raw_corpus.txt` | ✅ |
| `cleaned_corpus.txt` | ✅ |
| `tokenizer.py` | ✅ |
| `vocab.json` | ✅ |
| `encoded_tokens.csv` | ✅ |
| `embedding.py` | ✅ |
| `embedding.npy` | ✅ |
| `embedding_meta.json` | ✅ |
| `analysis.ipynb` | ✅ |
| `README.md` | ✅ |

## How to Run

```bash
# Text cleaning
python clean_corpus.py

# Tokenizer + vocab + encoding
python tokenizer.py

# Word embedding
python embedding.py
```

Lalu buka `analysis.ipynb` di Jupyter untuk melihat visualisasi dan analisis kuantitatif.
