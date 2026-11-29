# Isi dan Penyajian Dashboard

Dokumen menjelaskan ruang lingkup dashboard penelitian. Proses pembuatan dashboard menggunakan hasil ekspor pada folder `data/`. Proses pembentukan RFM dan clustering dilakukan di notebook penelitian, bukan saat dashboard dijalankan.

## Navigasi dan tampilan

Dashboard memiliki empat halaman: Overview, Customer Segmentation, Segment Insights & Business Recommendations, dan Model Comparison. 

Saat aplikasi dimulai, berkas diperiksa dari sisi kolom wajib, nilai kosong, jenis nilai, label cluster, ukuran sampel, profil, distribusi, dan metrik evaluasi. Kolom label sampel yang kosong di luar 5.000 nasabah merupakan kondisi yang diharapkan.

## Overview

Halaman ini merangkum hasil K-Means Full Data:

- jumlah nasabah dan cluster;
- Silhouette K-Means Full Data dan Inertia K-Means Full Data pada K=2;
- periode transaksi;
- distribusi jumlah dan persentase nasabah per segmen;
- profil ringkas segmen.

Nilai Full Data dibedakan dari hasil perbandingan sampel yang ditampilkan pada halaman Model Comparison.

## Customer Segmentation

Halaman ini hanya menggunakan label K-Means Full Data. Pengguna dapat memilih semua segmen atau satu segmen untuk melihat distribusi, profil mean dan median RFM, serta baris data nasabah. Jumlah baris tabel dapat dibatasi untuk eksplorasi; pembatasan tampilan tidak mengubah hasil clustering. Pencarian berdasarkan `customer_id` tersedia setelah kolom ID dipilih untuk ditampilkan.

## Segment Insights & Business Recommendations

Halaman ini menyajikan ukuran dan proporsi tiap segmen, median RFM, karakteristik segmen, serta rekomendasi retensi dan reaktivasi. Interpretasi mengacu pada profil K-Means Full Data. Rekomendasi merupakan usulan penelitian dan belum diuji efektivitasnya.

## Model Comparison

Perbandingan menggunakan K-Means Sampel 5000 dan K-Medoids Sampel 5000 pada nasabah yang sama dengan K=2. Halaman ini menampilkan:

- Silhouette dan Inertia untuk kedua model;
- runtime yang tercatat, ukuran sampel, jumlah cluster, dan jenis pusat cluster;
- grafik distribusi dan profil median RFM;
- agreement serta tabulasi silang label.

Silhouette dan Inertia dihitung pada sampel yang sama dalam ruang fitur RFM terstandardisasi. Inertia lebih kecil menunjukkan jumlah kuadrat jarak yang lebih kecil terhadap pusat cluster, tetapi perbandingan hanya bermakna pada data dan K yang sama. Inertia Full Data tidak dibandingkan dengan Inertia sampel, dan selisih Inertia saja tidak menjadi dasar untuk menyimpulkan keunggulan algoritma.

Label K-Medoids telah diselaraskan dengan K-Means sebelum agreement dihitung. Hasil K-Medoids di halaman ini hanya berlaku bagi sampel 5.000 nasabah.
