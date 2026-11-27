# Kebutuhan Dashboard

Dashboard Streamlit untuk menyampaikan hasil penelitian secara ringkas, interaktif, dan akademik. Gunakan CSV final di folder `data/` sebagai sumber data.

## Halaman dan navigasi

### 1. Overview
- KPI: jumlah nasabah, jumlah cluster, Silhouette K-Means, periode penelitian.
- Distribusi nasabah K-Means (jumlah dan persentase).
- Ringkasan segmen Aktif dan Pasif.
- Sumber semua segmentasi utama adalah K-Means.

### 2. Customer Segmentation
- Distribusi cluster K-Means.
- Profil mean dan median RFM per segmen menggunakan `profil_segmen_kmeans.csv`.
- Visualisasi perbandingan RFM yang mudah dibaca (misalnya bar chart profil atau heatmap).
- Plot RFM/PCA jika relevan. Jika PCA dihitung dari data RFM, jelaskan bahwa plot 2D adalah visualisasi, bukan fitur clustering tambahan.
- Gunakan `rfm_customers.csv` untuk visualisasi data individual atau filter yang sesuai.
- Hindari menampilkan customer_id secara default.

### 3. Segment Insights & Business Recommendations
- Tampilkan ukuran segmen, persentase, profil RFM, interpretasi, dan rekomendasi.
- Rekomendasi harus berupa implikasi/ide bisnis dari pola data, bukan klaim strategi telah terbukti efektif.
- Interpretasi label Aktif/Pasif harus mengikuti kolom segmen dan profil aktual.

### 4. Model Comparison
Gunakan `evaluasi_model.csv` dan `distribusi_cluster.csv`.
- Silhouette Score: K-Means 0,3510; K-Medoids 0,3514.
- Jumlah cluster kedua algoritma: 2.
- Data training: K-Means 65.333; K-Medoids 5.000.
- Data evaluasi Silhouette: 5.000 pada kedua algoritma.
- Runtime: K-Means tidak tercatat; K-Medoids 1,16 detik.
- Representasi pusat: centroid untuk K-Means, medoid untuk K-Medoids.
- Tampilkan catatan bahwa training K-Means dan K-Medoids memakai jumlah data berbeda, sedangkan Silhouette dievaluasi pada subset 5.000 yang sama.
- Jangan tampilkan runtime K-Means sebagai 0 atau estimasi.
- Selisih Silhouette 0,0004 sangat kecil; jangan menyebutnya keunggulan substantif.
- Distribusi anggota K-Medoids jangan dibandingkan tanpa menjelaskan konteks label untuk seluruh dataset dan ukuran training 5.000.

## Desain
- Modern, bersih, profesional, dan cocok untuk presentasi akademik.
- Bahasa Indonesia.
- Sidebar untuk navigasi halaman.
- Layout responsif, hierarchy visual jelas, tidak terlalu ramai.
- Gunakan Plotly untuk chart interaktif jika sesuai.
- Tidak perlu gambar, logo, atau aset eksternal.
- Hindari visual yang menyesatkan, dekorasi berlebihan, dan 3D yang tidak perlu.

## Validasi data
Pastikan file berikut ada:
- `data/rfm_customers.csv`
- `data/profil_segmen_kmeans.csv`
- `data/evaluasi_model.csv`
- `data/distribusi_cluster.csv`

Validasi kolom sesuai `data_dictionary.md`, missing values, total jumlah nasabah, dan konsistensi distribusi/profil. Jika ada ketidaksesuaian, jangan diam-diam memperbaiki atau mengarang nilai; laporkan dengan jelas.
