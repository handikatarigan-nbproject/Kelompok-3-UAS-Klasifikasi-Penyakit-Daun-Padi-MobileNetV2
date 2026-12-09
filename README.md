# Klasifikasi Penyakit Daun Padi dengan MobileNetV2

Repositori proyek UAS Kelompok 3 mata kuliah **Pengantar Algoritma Deep Learning**.

## Gambaran proyek
Proyek ini mengembangkan klasifikasi citra daun padi menggunakan transfer learning **MobileNetV2**. Eksperimen dalam notebook mencakup persiapan dataset dan deduplikasi, pembagian data stratified, perbandingan Feature Extraction dan Fine-Tuning, hyperparameter tuning, ablation study, evaluasi metrik klasifikasi, confusion matrix, Grad-CAM, analisis kesalahan, dan aplikasi demo Streamlit.

## Dataset
Dataset: https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india
Lisensi yang dicantumkan dalam notebook: CC BY 4.0. Empat kelas: Bacterialblight, Blast, Brownspot, dan Tungro.

**Batasan:** dataset tidak memiliki kelas daun sehat. Model hanya memilih di antara empat kelas yang tersedia dan bukan alat diagnosis agronomi lapangan.

## Struktur repositori
- notebooks/ — notebook eksperimen UAS.
- src/ — kode aplikasi Streamlit dan dependensinya.
- data/ — informasi dan lokasi dataset; data mentah tidak disimpan di Git.
- models/ — tempat file model hasil pelatihan.
- reports/ — tempat grafik, tabel, konfigurasi, confusion matrix, dan hasil eksperimen.

## Menjalankan notebook
1. Buka notebook di Google Colab.
2. Jalankan sel secara berurutan dari awal sampai akhir.
3. Notebook mengunduh dataset melalui Hugging Face dan menghasilkan model serta artefak eksperimen di folder kerja /content/UAS_Padi.
4. Unduh artefak yang diperlukan, lalu letakkan pada folder repositori yang sesuai.

## Menjalankan aplikasi Streamlit
Aplikasi memerlukan file model terlatih. Secara default aplikasi mencari models/mobilenetv2_fine_tuning.keras.

```bash
pip install -r src/requirements.txt
streamlit run src/app.py
```

Jika memilih model Feature Extraction sebagai model final, sesuaikan MODEL_PATH pada src/app.py menjadi mobilenetv2_feature_extraction.keras.

## Status berkas
Notebook UAS dan kode aplikasi dimasukkan sebagai sumber proyek. **Bobot model, dataset mentah, serta keluaran eksperimen (grafik/CSV/confusion matrix/Grad-CAM) belum disertakan pada commit awal ini**, karena berkas hasil pelatihan/arsip hasil belum tersedia di file yang dapat diunggah saat penyusunan repositori. Tambahkan artefak asli setelah diunduh dari Google Colab; jangan membuat hasil eksperimen pengganti.

## Sitasi dataset
Prabira Kumar Sethy et al., Rice Leaf Disease Image Samples. Tautan dataset sumber dan atribusi rinci dicantumkan dalam notebook.