# Bank Customer Segmentation Dashboard

Dashboard interaktif Streamlit untuk penelitian segmentasi nasabah bank menggunakan analisis RFM dan perbandingan K-Means vs K-Medoids.

## Cara menyiapkan
1. Masukkan notebook penelitian ke folder utama (`notebook.ipynb`).
2. Masukkan empat file CSV hasil ekspor ke folder `data/`:
   - `rfm_customers.csv`
   - `profil_segmen_kmeans.csv`
   - `evaluasi_model.csv`
   - `distribusi_cluster.csv`
3. Buka folder project melalui VS Code.
4. Gunakan Codex dengan instruksi yang tersedia di `docs/prompt_for_codex.md`.

Dashboard menggunakan hasil K-Means sebagai segmentasi utama. Hasil K-Medoids hanya digunakan pada halaman perbandingan algoritma.

## Menjalankan dashboard
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Catatan
- Jangan menyertakan data mentah sensitif atau identitas pribadi.
- Dashboard harus menggunakan label K-Means sebagai segmentasi utama.
- Hasil K-Medoids hanya ditampilkan pada halaman perbandingan.
- Jika suatu kolom tidak tersedia, jangan membuat data atau metrik palsu; tampilkan pesan yang jelas atau sembunyikan visual yang bergantung pada kolom tersebut.
