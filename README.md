# Dashboard Segmentasi Nasabah Bank

Dashboard ini menyajikan hasil penelitian **Perbandingan Algoritma K-Means dan K-Medoids untuk Segmentasi Nasabah Bank Berdasarkan Perilaku Transaksi Menggunakan Analisis RFM**. Aplikasi dibuat dengan Streamlit dan menampilkan hasil pengolahan pada periode transaksi 2019–2023.

## Ruang lingkup

Segmentasi utama menggunakan K-Means yang dilatih pada seluruh 78.866 nasabah. Hasil ini digunakan pada halaman Overview, Customer Segmentation, dan Segment Insights & Business Recommendations.

Perbandingan K-Means dan K-Medoids menggunakan sampel 5.000 nasabah yang sama dengan K=2. Kedua model menggunakan fitur RFM yang telah ditransformasi dan distandardisasi. Hasil K-Medoids pada dashboard hanya berlaku untuk sampel tersebut.

Dashboard membaca hasil ekspor penelitian yang tersedia dan tidak membentuk ulang RFM atau melatih ulang model.

## Struktur berkas

```text
.
├── app.py
├── bank_segmentation_datmin.ipynb
├── data/
│   ├── data_nasabah.csv
│   ├── profil_segmen.csv
│   ├── distribusi_cluster.csv
│   └── evaluasi_model.csv
├── docs/
│   ├── dashboard_requirements.md
│   ├── data_dictionary.md
│   └── project_context.md
└── requirements.txt
```

Folder `data/` dikecualikan dari Git melalui `.gitignore`. Setelah clone, letakkan empat berkas ekspor penelitian di folder tersebut agar dashboard dapat dijalankan. Berkas ekspor perlu dibagikan terpisah dari repository.

## Menjalankan dashboard

Gunakan Python yang sudah terpasang, lalu jalankan dari folder project:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Dashboard memeriksa kolom, nilai, dan konsistensi antarberkas saat dimulai. Jika berkas tidak lengkap atau hasilnya tidak konsisten, aplikasi menampilkan pesan validasi.

## Halaman dashboard

- **Overview** merangkum hasil K-Means Full Data.
- **Customer Segmentation** menampilkan distribusi, profil RFM, dan eksplorasi data nasabah dari K-Means Full Data.
- **Segment Insights & Business Recommendations** menyajikan karakteristik segmen dan usulan strategi bisnis.
- **Model Comparison** membandingkan K-Means dan K-Medoids pada sampel 5.000 nasabah yang sama.

`customer_id` disembunyikan secara default pada tabel eksplorasi.
