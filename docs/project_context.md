# Konteks Penelitian

## Judul

**Perbandingan Algoritma K-Means dan K-Medoids untuk Segmentasi Nasabah Bank Berdasarkan Perilaku Transaksi Menggunakan Analisis RFM**

Penelitian menggunakan data transaksi perbankan India pada 1 Januari 2019 sampai 31 Desember 2023. Transaksi yang dianalisis berstatus `Success`, bertipe `Debit`, memiliki `customer_id` dan tanggal transaksi yang valid, serta memiliki nominal lebih dari nol.

## Pembentukan fitur RFM

Tabel RFM dibentuk pada tingkat nasabah dari transaksi yang memenuhi kriteria penelitian.

| Fitur | Perhitungan |
|---|---|
| Recency | Selisih hari antara 1 Januari 2024 dan tanggal transaksi terakhir nasabah |
| Frequency | Jumlah `transaction_id` unik milik nasabah |
| Monetary | Jumlah `transaction_amount` milik nasabah |

`customer_id` berfungsi sebagai pengenal dan kunci pengelompokan. Kolom tersebut tidak digunakan sebagai fitur clustering. Sebelum clustering, Frequency dan Monetary ditransformasi menggunakan `log1p`, kemudian ketiga fitur RFM distandardisasi dengan `StandardScaler`.

## Segmentasi utama: K-Means Full Data

K-Means dengan K=2 dilatih pada seluruh 78.866 nasabah. Hasilnya menjadi dasar segmentasi utama dashboard.

| Cluster | Segmen | Nasabah | Persentase |
|---:|---|---:|---:|
| 0 | Aktif | 51.790 | 65,67% |
| 1 | Pasif | 27.076 | 34,33% |

Evaluasi untuk K-Means Full Data pada K=2 menghasilkan Silhouette **0,364788** dan Inertia **144195,839540**. Kedua nilai tersebut dihitung pada data RFM yang telah ditransformasi dan distandardisasi.

## Perbandingan algoritma pada sampel

Perbandingan K-Means dan K-Medoids menggunakan 5.000 nasabah yang dipilih dengan `RandomState(42)`. Kedua model menggunakan baris nasabah, fitur RFM, preprocessing, dan K=2 yang sama. Label K-Medoids diselaraskan dengan label K-Means sebelum menghitung agreement.

| Algoritma | Silhouette | Inertia | Runtime tercatat | Pusat cluster |
|---|---:|---:|---:|---|
| K-Means Sampel 5000 | 0,3603 | 9186,8402 | 0,031753 detik | Centroid |
| K-Medoids Sampel 5000 | 0,3349 | 9560,7009 | 1,936308 detik | Medoid |

Silhouette dan Inertia pada tabel dihitung pada sampel yang sama dalam ruang fitur RFM terstandardisasi. Inertia K-Medoids dihitung secara manual sebagai jumlah kuadrat jarak nasabah ke medoid klasternya, menggunakan definisi yang sama seperti K-Means. Nilai Inertia membantu membaca kekompakan dalam basis data dan K yang sama; perbedaan nilai saja tidak menunjukkan bahwa satu algoritma lebih baik.

Setelah penyelarasan label, 4.597 dari 5.000 nasabah memiliki label cluster yang sama (91,94%). Label K-Medoids hanya digunakan untuk perbandingan pada sampel, bukan sebagai segmentasi seluruh nasabah.

Runtime yang dicatat adalah hasil pengukuran pada eksekusi notebook. Waktu dapat berbeda menurut lingkungan komputasi.

## Interpretasi segmen

Cluster 0 diberi nama Aktif dan Cluster 1 diberi nama Pasif berdasarkan perbandingan profil RFM. Pada K-Means Full Data, segmen Aktif memiliki median Recency 195 hari, Frequency 5 transaksi, dan Monetary 43.888,20. Segmen Pasif memiliki median Recency 649 hari, Frequency 2 transaksi, dan Monetary 5.692,65.

Rekomendasi bisnis pada dashboard merupakan usulan berdasarkan karakteristik segmen. Penelitian ini tidak menguji efektivitas rekomendasi tersebut.

## Sumber hasil dan perlindungan data

Notebook `bank_segmentation_datmin.ipynb` mencatat proses analisis dan evaluasi. Berkas pada folder `data/` merupakan hasil ekspor yang dibaca dashboard. Metrik K-Means Full Data ditampilkan dari hasil evaluasi K=2 di notebook; metrik perbandingan sampel dibaca dari `evaluasi_model.csv`.

Tabel eksplorasi menyembunyikan `customer_id` secara default.
