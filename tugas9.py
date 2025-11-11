import streamlit as st
import Orange
import pickle
import os

# Supaya Orange tidak mencoba memuat GUI (PyQt/PySide)
os.environ["DISPLAY"] = ":0"
os.environ["QT_QPA_PLATFORM"] = "offscreen"

# Judul aplikasi
st.title("🌸 Prediksi Kategori Bunga Iris")
st.write("Masukkan nilai fitur untuk memprediksi jenis bunga Iris menggunakan model dari Orange (.pkcls).")

# Load model dari file .pkcls
try:
    with open("tugas9.pkcls", "rb") as f:
        model = pickle.load(f)
except Exception as e:
    st.error(f"Gagal memuat model: {e}")
    st.stop()

# Input fitur
st.subheader("Masukkan Nilai Fitur:")

sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, max_value=10.0, value=5.1)
sepal_width = st.number_input("Sepal Width (cm)", min_value=0.0, max_value=10.0, value=3.5)
petal_length = st.number_input("Petal Length (cm)", min_value=0.0, max_value=10.0, value=1.4)
petal_width = st.number_input("Petal Width (cm)", min_value=0.0, max_value=10.0, value=0.2)

# Tombol prediksi
if st.button("🌼 Prediksi"):
    try:
        # Buat data baru untuk prediksi
        new_data = Orange.data.Table(model.domain, [[sepal_length, sepal_width, petal_length, petal_width]])

        # Prediksi
        prediction = model(new_data)[0]

        # Tampilkan hasil
        st.success(f"Hasil Prediksi: **{prediction}**")
    except Exception as e:
        st.error(f"Terjadi kesalahan saat memprediksi: {e}")
