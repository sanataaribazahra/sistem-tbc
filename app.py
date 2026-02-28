import streamlit as st
import pandas as pd

st.title("Sistem Pencatatan TBC Sederhana")

# Simpan data di session state
if "data" not in st.session_state:
    st.session_state.data = []

# Form input
with st.form("form_pasien"):
    nama = st.text_input("Nama Pasien")
    umur = st.number_input("Umur", min_value=0)
    status_bta = st.selectbox("Status BTA", ["Positif", "Negatif"])
    submit = st.form_submit_button("Simpan Data")

    if submit:
        st.session_state.data.append({
            "Nama": nama,
            "Umur": umur,
            "Status BTA": status_bta
        })
        st.success("Data berhasil disimpan!")

# Tampilkan data
if st.session_state.data:
    df = pd.DataFrame(st.session_state.data)
    st.subheader("Data Pasien")
    st.dataframe(df)

    total = len(df)
    positif = len(df[df["Status BTA"] == "Positif"])

    st.write("Total Pasien:", total)
    st.write("Jumlah BTA Positif:", positif)
