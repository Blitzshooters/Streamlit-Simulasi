# Profit Policy Simulator

Aplikasi simulasi kebijakan keuntungan toko berbasis regresi linear, dibangun dengan Streamlit.

## Fitur

- Simulasi *what-if* dengan parameter Anggaran Iklan dan Besaran Diskon
- Perbandingan hasil prediksi vs kondisi baseline
- Rincian perhitungan matematis model regresi linear
- Visualisasi perbandingan Baseline vs Intervensi

## Cara Menjalankan Secara Lokal

1. Clone repository ini:
   ```bash
   git clone https://github.com/<username>/<repo-name>.git
   cd <repo-name>
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Jalankan aplikasi:
   ```bash
   streamlit run app.py
   ```

## Deploy ke Streamlit Community Cloud

1. Push repository ke GitHub
2. Buka [share.streamlit.io](https://share.streamlit.io)
3. Klik **New app** → pilih repo, branch `main`, dan file `app.py`
4. Klik **Deploy**

## Struktur Proyek

```
├── app.py                  # Aplikasi utama
├── requirements.txt        # Dependencies Python
├── .streamlit/
│   └── config.toml         # Konfigurasi tema Streamlit
├── .gitignore
└── README.md
```
