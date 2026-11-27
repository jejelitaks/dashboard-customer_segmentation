# Konteks Penelitian

## Judul
Perbandingan K-Means dan K-Medoids dalam Segmentasi Nasabah Bank Menggunakan Analisis RFM

## Tujuan
Segmentasi nasabah berdasarkan perilaku transaksi dengan fitur RFM, kemudian membandingkan hasil K-Means dan K-Medoids.

## Dataset dan periode
- Dataset: Indian Banking Transactions 2019–2024 dari Kaggle.
- Periode analisis: 1 Januari 2019 sampai 31 Desember 2023 (tanggal akhir eksklusif sebelum 1 Januari 2024).
- Snapshot date Recency: 1 Januari 2024.
- Transaksi yang digunakan: transaction_direction = Debit dan transaction_status = Success.
- Nasabah tanpa transaksi yang memenuhi filter tidak masuk perhitungan RFM.

## Definisi fitur
- Recency: hari antara snapshot date dan tanggal transaksi terakhir nasabah.
- Frequency: jumlah transaction_id unik nasabah.
- Monetary: jumlah transaction_amount transaksi yang memenuhi filter.
- customer_id adalah identifier/grouping, bukan fitur clustering.

## Hasil final yang menjadi acuan
- Total nasabah pada dataset RFM final: 65.333.
- K optimal: 2.
- K-Means adalah algoritma utama untuk dashboard segmentasi.
- K-Medoids hanya ditampilkan pada halaman perbandingan.

## Hasil evaluasi
| Metrik | K-Means | K-Medoids |
|---|---:|---:|
| Jumlah cluster | 2 | 2 |
| Data training | 65.333 | 5.000 |
| Data evaluasi Silhouette | 5.000 | 5.000 |
| Silhouette Score | 0,3510 | 0,3514 |
| Runtime | Tidak tercatat | 1,16 detik |
| Representasi pusat cluster | Centroid (rata-rata) | Medoid (nasabah nyata) |

Silhouette kedua algoritma dihitung pada subset 5.000 nasabah yang sama. K-Means dilatih menggunakan seluruh 65.333 nasabah, sedangkan K-Medoids dilatih pada sampel 5.000 nasabah. Perbedaan ukuran training perlu disampaikan sebagai keterbatasan perbandingan.

Runtime K-Means tidak tercatat. Jangan mengisi dengan 0 atau mengestimasi.

Selisih Silhouette Score sebesar 0,0004 sangat kecil. Jangan menyimpulkan salah satu algoritma unggul secara substantif hanya berdasarkan selisih ini.

## Hasil profil K-Means
- Aktif (cluster 0): 34.369 nasabah (52,61%).
  - Mean Recency: 160,45; median: 131.
  - Mean Frequency: 2,84; median: 3.
  - Mean Monetary: 84.419,30; median: 14.728,10.
- Pasif (cluster 1): 30.964 nasabah (47,39%).
  - Mean Recency: 383,61; median: 392.
  - Mean Frequency: 1,25; median: 1.
  - Mean Monetary: 10.619,66; median: 2.000.

## Distribusi K-Medoids (label tersedia pada file individual)
- Aktif (cluster 0): 35.112 nasabah (53,74%).
- Pasif (cluster 1): 30.221 nasabah (46,26%).
- Label K-Medoids pada file individual tersedia untuk seluruh 65.333 baris. Pastikan dashboard menyatakan bahwa model fit menggunakan 5.000 sampel; label untuk keseluruhan data adalah hasil penugasan/pemetaan jika memang sesuai prosedur notebook. Jangan menyimpulkan mekanismenya lebih jauh tanpa memeriksa notebook.

## Agreement
- Agreement label yang dilaporkan: 96,94%; verifikasi dari file/hasil notebook sebelum menampilkan.
- Jangan menghitung agreement dari nomor cluster mentah tanpa menyelaraskan label cluster terlebih dahulu, karena label cluster bisa tertukar.

## Prinsip
- Gunakan file CSV final sebagai sumber angka utama.
- Jangan training ulang, preprocessing ulang, atau mengubah hasil.
- Jangan membuat angka, kolom, atau interpretasi yang tidak didukung data.
