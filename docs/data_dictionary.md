# Kamus Data Ekspor

Keempat berkas di folder `data/` merupakan hasil ekspor penelitian dan digunakan sebagai sumber data dashboard.

## `data_nasabah.csv`

Berisi 78.866 baris nasabah. Kolom RFM dan label K-Means Full Data tersedia untuk seluruh baris. Label K-Means dan K-Medoids untuk perbandingan hanya tersedia bagi 5.000 nasabah sampel yang sama.

| Kolom | Keterangan |
|---|---|
| `customer_id` | Pengenal nasabah dan kunci penggabungan; disembunyikan secara default pada tabel dashboard |
| `Recency` | Jumlah hari antara 1 Januari 2024 dan tanggal transaksi terakhir nasabah |
| `Frequency` | Jumlah transaksi unik yang memenuhi kriteria penelitian |
| `Monetary` | Jumlah nominal transaksi yang memenuhi kriteria penelitian |
| `cluster_kmeans` | Label hasil K-Means Full Data |
| `segmen_kmeans` | Nama segmen untuk label K-Means Full Data |
| `cluster_kmeans_sample` | Label K-Means pada sampel 5.000 nasabah |
| `cluster_kmedoids_sample` | Label K-Medoids pada sampel yang sama |
| `segmen_kmeans_sample` | Nama segmen untuk label K-Means sampel |
| `segmen_kmedoids_sample` | Nama segmen untuk label K-Medoids sampel |
| `is_sample_5000` | Penanda apakah nasabah termasuk sampel perbandingan |

Empat kolom label sampel bernilai kosong bagi 73.866 nasabah di luar sampel. Kekosongan tersebut disengaja dan bukan label yang hilang pada segmentasi utama.

## `profil_segmen.csv`

Berisi enam baris profil untuk tiga kombinasi algoritma dan basis data: K-Means Full Data, K-Means Sampel 5000, serta K-Medoids Sampel 5000.

Kolomnya adalah `algoritma`, `basis_data`, `cluster`, `segmen`, `jumlah_nasabah`, `mean_recency`, `median_recency`, `mean_frequency`, `median_frequency`, `mean_monetary`, `median_monetary`, dan `persen_nasabah`.

## `distribusi_cluster.csv`

Berisi jumlah dan persentase nasabah untuk setiap cluster pada tiga kombinasi algoritma dan basis data yang sama seperti `profil_segmen.csv`. Kolomnya adalah `algoritma`, `basis_data`, `cluster`, `jumlah_nasabah`, `segmen`, dan `persen_nasabah`.

## `evaluasi_model.csv`

Berisi dua baris evaluasi perbandingan: K-Means Sampel 5000 dan K-Medoids Sampel 5000. Keduanya menggunakan K=2 dan jumlah data training 5.000.

| Kolom | Keterangan |
|---|---|
| `algoritma` | Nama algoritma |
| `jumlah_cluster` | Jumlah cluster yang digunakan |
| `jumlah_data_training` | Jumlah nasabah yang digunakan untuk melatih model |
| `silhouette_score` | Nilai Silhouette pada sampel 5.000 nasabah |
| `inertia` | Jumlah kuadrat jarak nasabah terhadap pusat cluster pada fitur RFM terstandardisasi |
| `runtime_detik` | Waktu fit yang tercatat pada eksekusi notebook |
| `pusat_klaster` | Jenis pusat cluster: centroid atau medoid |
| `agreement_persen` | Persentase label yang sama setelah penomoran cluster diselaraskan |

Nilai `inertia` K-Medoids dihitung secara manual dari jarak nasabah ke medoid dengan definisi jumlah kuadrat jarak yang sama. Runtime dapat berubah menurut lingkungan komputasi.

## Basis hasil

K-Means Full Data menjadi dasar segmentasi utama dan halaman Overview, Customer Segmentation, serta Segment Insights & Business Recommendations. Hasil perbandingan K-Means dan K-Medoids terbatas pada sampel 5.000 nasabah dan ditampilkan pada halaman Model Comparison.
