from pathlib import Path

import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "mobilenetv2_fine_tuning.keras"
CLASS_NAMES = ["Bacterialblight", "Blast", "Brownspot", "Tungro"]
IMG_SIZE = 160

@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"File model tidak ditemukan: {MODEL_PATH}. "
            "Jalankan notebook UAS dan letakkan model hasil pelatihan di folder models/."
        )
    return tf.keras.models.load_model(MODEL_PATH)

st.title("Klasifikasi Penyakit Daun Padi")
st.caption("Demo akademik untuk empat kelas dataset; bukan diagnosis agronomi.")
uploaded = st.file_uploader("Unggah gambar daun padi", type=["jpg", "jpeg", "png"])

if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Gambar yang diunggah", use_container_width=True)
    arr = np.asarray(image.resize((IMG_SIZE, IMG_SIZE)), dtype=np.float32)
    arr = tf.keras.applications.mobilenet_v2.preprocess_input(arr)
    arr = np.expand_dims(arr, axis=0)
    model = load_model()
    probabilities = model.predict(arr, verbose=0)[0]
    best = int(np.argmax(probabilities))
    st.subheader("Hasil prediksi")
    st.write(f"**{CLASS_NAMES[best]}**")
    st.write(f"Confidence: **{probabilities[best] * 100:.2f}%**")
    st.bar_chart({CLASS_NAMES[i]: float(probabilities[i]) for i in range(len(CLASS_NAMES))})
    st.warning("Model hanya mengenali empat kategori penyakit pada dataset. Foto daun sehat atau kondisi di luar dataset dapat salah diklasifikasikan.")