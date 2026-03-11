import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Dashboard Hasil Angket Siswa")

# Upload file
uploaded_file = st.file_uploader("Upload file Excel", type=["xlsx"])

if uploaded_file is not None:
    
    # Membaca data
    df = pd.read_excel(uploaded_file, header=1)

    # Hapus kolom kosong
    df = df.drop(columns=["Unnamed: 0"])

    st.subheader("Data Responden")
    st.dataframe(df)

    # Ambil hanya kolom soal
    soal_cols = df.columns[1:]

    # Hitung rata-rata
    mean_scores = df[soal_cols].mean()

    st.subheader("Rata-rata Tiap Soal")

    fig, ax = plt.subplots(figsize=(10,5))
    mean_scores.plot(kind='bar', ax=ax)

    ax.set_ylabel("Rata-rata Skor")
    ax.set_xlabel("Soal")
    ax.set_title("Rata-rata Jawaban Angket")

    st.pyplot(fig)

    # Pilih soal
    st.subheader("Distribusi Jawaban")

    selected_question = st.selectbox(
        "Pilih Soal",
        soal_cols
    )

    fig2, ax2 = plt.subplots()

    sns.countplot(x=df[selected_question], ax=ax2)

    ax2.set_title(f"Distribusi Jawaban {selected_question}")
    ax2.set_xlabel("Skor")
    ax2.set_ylabel("Jumlah Siswa")

    st.pyplot(fig2)

    # Statistik
    st.subheader("Statistik Angket")

    st.write("Rata-rata keseluruhan:", df[soal_cols].mean().mean())
    st.write("Nilai maksimum:", df[soal_cols].max().max())
    st.write("Nilai minimum:", df[soal_cols].min().min())