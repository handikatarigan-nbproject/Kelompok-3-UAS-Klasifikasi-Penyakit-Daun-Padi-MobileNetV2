# Klasifikasi Penyakit Daun Padi dengan MobileNetV2

Repositori proyek UAS Kelompok 3 mata kuliah Pengantar Algoritma Deep Learning.

## Gambaran proyek
Proyek ini mengembangkan klasifikasi citra daun padi menggunakan transfer learning MobileNetV2. Notebook mencakup persiapan dan pembagian dataset, Feature Extraction, Fine-Tuning, hyperparameter tuning, ablation study, evaluasi, confusion matrix, analisis kesalahan, dan demo Streamlit.

## Dataset
Dataset: https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india
Empat kelas: Bacterialblight, Blast, Brownspot, dan Tungro. Notebook mencatat lisensi CC BY 4.0; ikuti ketentuan atribusi sumber dataset.

Catatan: dataset tidak memiliki kelas daun sehat. Model hanya memprediksi empat kelas tersebut dan bukan alat diagnosis agronomi.

## Struktur repository
- notebooks/ — notebook eksperimen UAS.
- src/ — aplikasi Streamlit dan dependensi.
- models/ — dua model hasil pelatihan.
- reports/ — grafik, tabel, konfigurasi, confusion matrix, dan analisis hasil.
- data/ — informasi sumber dataset. Dataset mentah tidak disimpan di Git.

## Model tersimpan
- models/mobilenetv2_feature_extraction.keras
- models/mobilenetv2_fine_tuning.keras

Kedua model tersedia di repository. Aplikasi Streamlit saat ini diarahkan ke model Fine-Tuning melalui MODEL_PATH di src/app.py. Jika ingin menggunakan Feature Extraction, ubah path model pada kode aplikasi.

## Menjalankan aplikasi
Pastikan dependensi terpasang dan file model berada pada folder models/.

```bash
pip install -r src/requirements.txt
streamlit run src/app.py
```

## Hasil eksperimen
Artefak evaluasi dan visualisasi tersedia di folder reports/. Angka evaluasi yang dilaporkan harus mengacu pada CSV/hasil notebook, bukan confidence dari satu gambar contoh.

## Menjalankan notebook
Buka notebooks/UAS_Klasifikasi_Penyakit_Daun_Padi_MobileNetV2.ipynb di Google Colab dan jalankan sel secara berurutan. Notebook mengambil dataset dari Hugging Face dan menyimpan artefak eksperimen pada direktori kerja yang ditentukan di notebook.