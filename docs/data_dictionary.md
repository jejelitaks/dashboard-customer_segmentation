# Data Dictionary

## 1. `data/rfm_customers.csv`
Satu baris per customer (65.333 baris).

| Kolom | Tipe / arti |
|---|---|
| `customer_id` | ID nasabah |
| `Recency` | Hari sejak transaksi terakhir |
| `Frequency` | Jumlah transaksi |
| `Monetary` | Total nominal transaksi |
| `cluster_kmeans` | Label cluster K-Means (0/1) |
| `segmen_kmeans` | Nama segmen K-Means (Aktif/Pasif) |
| `cluster_kmedoids` | Label cluster K-Medoids |
| `segmen_kmedoids` | Nama segmen K-Medoids |

## 2. `data/profil_segmen_kmeans.csv`
Dua baris ringkasan cluster K-Means.

| Kolom | Arti |
|---|---|
| `segmen_kmeans` | Nama segmen |
| `jumlah_nasabah` | Jumlah anggota segmen |
| `mean_recency` | Rata-rata Recency |
| `median_recency` | Median Recency |
| `mean_frequency` | Rata-rata Frequency |
| `median_frequency` | Median Frequency |
| `mean_monetary` | Rata-rata Monetary |
| `median_monetary` | Median Monetary |
| `persen_nasabah` | Persentase anggota segmen |

## 3. `data/evaluasi_model.csv`
Dua baris, satu per algoritma.

| Kolom | Arti |
|---|---|
| `algoritma` | K-Means atau K-Medoids |
| `jumlah_cluster` | Jumlah cluster |
| `jumlah_data_training` | Banyak data saat model training |
| `jumlah_data_silhouette` | Jumlah data yang dipakai untuk evaluasi Silhouette |
| `silhouette_score` | Nilai Silhouette |
| `runtime_detik` | Runtime fit, NaN jika tidak tercatat |
| `pusat_klaster` | Jenis pusat cluster: centroid atau medoid |

## 4. `data/distribusi_cluster.csv`
Empat baris, dua cluster per algoritma.

| Kolom | Arti |
|---|---|
| `algoritma` | K-Means atau K-Medoids |
| `cluster` | Nomor cluster |
| `jumlah_nasabah` | Jumlah anggota |
| `segmen` | Nama segmen |
| `persen_nasabah` | Persentase anggota |

## Catatan penggunaan
- Jangan menganggap label nomor cluster bermakna urutan kualitas.
- Label Aktif/Pasif berasal dari hasil interpretasi RFM.
- Jangan menampilkan ID customer secara default.
- Gunakan nilai CSV aktual dan jangan membuat data dummy.
