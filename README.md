# 🚲 Bike Sharing Dashboard

Proyek ini merupakan analisis data pada dataset Bike Sharing untuk memahami pola penyewaan sepeda berdasarkan musim, kondisi cuaca, hari kerja, serta waktu (jam).

---

## 📁 Struktur Folder

```
BFAD_Ilyas Abdul Aziz/
├── dashboard/
│   ├── dashboard.py
│   └── main_data.csv
├── data/
│   ├── day.csv
│   └── hour.csv
├── notebook.ipynb
├── requirements.txt
├── README.md
└── url.txt
```

---

## 📊 Dataset

Dataset yang digunakan adalah **Bike Sharing Dataset**, yang berisi data penyewaan sepeda berdasarkan:

- Hari (`day.csv`)
- Jam (`hour.csv`)

Fitur utama meliputi:
- Musim (season)
- Cuaca (weathersit)
- Suhu (temp, atemp)
- Kelembaban (hum)
- Hari kerja (workingday)
- Jumlah pengguna casual & registered
- Total penyewaan (cnt)

---

## ❓ Pertanyaan Bisnis

1. Bagaimana pengaruh musim terhadap jumlah penyewaan sepeda?
2. Bagaimana pengaruh kondisi cuaca terhadap jumlah penyewaan sepeda?
3. Bagaimana perbedaan jumlah pengguna terdaftar pada hari kerja dan akhir pekan?

---

## 💡 Insight Utama

- Penyewaan sepeda tertinggi terjadi pada musim **Fall dan Summer**.
- Kondisi cuaca sangat memengaruhi penggunaan, di mana cuaca **cerah menghasilkan penyewaan tertinggi**, sementara hujan menurunkan jumlah penyewaan secara signifikan.
- Pengguna terdaftar (**registered user**) lebih aktif pada **hari kerja** dibandingkan akhir pekan.
- Pola penyewaan menunjukkan **puncak pada pagi dan sore hari**, yang mengindikasikan penggunaan untuk aktivitas commuting.

---

## ⚙️ Setup Environment

Install semua dependency:

```bash
pip install -r requirements.txt
```

---

## ▶️ Menjalankan Dashboard

Jalankan perintah berikut:

```bash
streamlit run dashboard/dashboard.py
```

Dashboard akan otomatis terbuka di browser:

```
http://localhost:8501
```

---

## 🌐 Deploy Dashboard

Link dashboard dapat dilihat pada file:

```
url.txt
```

---

## 👤 Author

**Ilyas Abdul Aziz**
