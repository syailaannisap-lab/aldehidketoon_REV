import streamlit as st

# ===================== CONFIG =====================
st.set_page_config(
    page_title="Identifikasi Aldehid dan Keton",
    page_icon="🧪",
    layout="wide"
)

# ===================== CSS =====================
st.markdown("""
<style>

.stApp{
background: linear-gradient(
135deg,
#0ea5e9,
#2563eb,
#7c3aed
);
}

section[data-testid="stSidebar"]{
background:#111827;
}

h1,h2,h3{
color:white !important;
}

p,li{
color:white !important;
font-size:17px;
}

.card{
background:rgba(255,255,255,0.12);
backdrop-filter: blur(10px);
padding:25px;
border-radius:20px;
margin-bottom:20px;
box-shadow:0px 4px 20px rgba(0,0,0,0.2);
}

.banner{
background:linear-gradient(
90deg,
#f59e0b,
#ef4444
);
padding:30px;
border-radius:20px;
text-align:center;
margin-bottom:25px;
}

</style>
""", unsafe_allow_html=True)

# ===================== SIDEBAR =====================
menu = st.sidebar.radio(
    "📚 Menu",
    [
        "Beranda",
        "Teori Dasar",
        "Identifikasi",
        "Metode Pengujian",
        "Penyebab Tidak Bereaksi",
        "Keterbatasan",
        "Aplikasi"
    ]
)

# ===================== BERANDA =====================
if menu == "Beranda":

    st.markdown("""
    <div class="banner">
    <h1>🧪 IDENTIFIKASI ALDEHID DAN KETON</h1>
    <p>Website Pembelajaran Kimia Organik</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>📖 Tentang Website</h3>

    Website ini dibuat untuk membantu memahami
    identifikasi senyawa aldehid dan keton melalui
    teori dasar, metode pengujian, keterbatasan,
    serta aplikasinya dalam kehidupan sehari-hari.

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>👥 Kelompok 6</h3>

    • Arrobia <br>
    • Rafi <br>
    • Syaila <br>
    • Syifa M <br>
    • Yusela

    </div>
    """, unsafe_allow_html=True)

# ===================== TEORI =====================
elif menu == "Teori Dasar":

    st.title("📖 Teori Dasar")

    st.markdown("""
### Aldehid
Aldehid adalah senyawa organik yang memiliki gugus fungsi **-CHO**.
Gugus karbonil terletak di ujung rantai karbon.

### Keton
Keton adalah senyawa organik yang memiliki gugus fungsi **>C=O**.
Gugus karbonil terletak di tengah rantai karbon.
""")

    st.subheader("🧪 Sifat Fisika")

    st.markdown("""
- Bersifat polar
- Memiliki titik didih relatif tinggi
- Larut dalam air untuk rantai pendek
- Berbau khas
""")

    st.subheader("⚗️ Sifat Kimia")

    st.markdown("""
- Mengalami reaksi adisi nukleofilik
- Aldehid mudah teroksidasi
- Keton lebih sukar teroksidasi
- Dapat membentuk hemiasetal dan asetal
""")

# ===================== IDENTIFIKASI =====================
elif menu == "Identifikasi":

    st.title("🔬 Identifikasi Aldehid dan Keton")

    st.markdown("""
### Perbedaan Aldehid dan Keton

| Aldehid | Keton |
|----------|----------|
| Gugus karbonil di ujung rantai | Gugus karbonil di tengah rantai |
| Mudah teroksidasi | Sulit teroksidasi |
| Memberi hasil positif Tollens | Umumnya negatif Tollens |
| Memberi hasil positif Fehling | Umumnya negatif Fehling |
""")

# ===================== PENGUJIAN =====================
elif menu == "Metode Pengujian":

    st.title("⚗️ Metode Pengujian")

    st.subheader("1️⃣ Uji Tollens")

    st.success("Positif → Terbentuk cermin perak")

    st.markdown("""
**Alasan:**

Aldehid mampu mereduksi ion Ag⁺ menjadi Ag sehingga
terbentuk lapisan perak pada dinding tabung reaksi.
""")

    st.error("Negatif → Tidak terbentuk cermin perak")

    st.markdown("""
**Alasan:**

Keton tidak mampu mereduksi ion Ag⁺.
""")

    st.divider()

    st.subheader("2️⃣ Uji Fehling")

    st.success("Positif → Endapan merah bata")

    st.markdown("""
Aldehid mereduksi ion Cu²⁺ menjadi Cu₂O.
""")

    st.error("Negatif → Larutan tetap biru")

    st.markdown("""
Keton tidak mampu mereduksi ion Cu²⁺.
""")

    st.divider()

    st.subheader("3️⃣ Uji Schiff")

    st.success("Positif → Warna magenta")

    st.markdown("""
Aldehid bereaksi dengan pereaksi Schiff.
""")

    st.error("Negatif → Tidak ada perubahan warna")

    st.markdown("""
Keton umumnya tidak bereaksi.
""")

# ===================== TIDAK BEREAKSI =====================
elif menu == "Penyebab Tidak Bereaksi":

    st.title("❌ Penyebab Tidak Bereaksi")

    st.markdown("""
Hasil negatif tidak selalu berarti sampel bukan aldehid.

Kemungkinan penyebab:

- Konsentrasi sampel terlalu rendah.
- Pereaksi sudah rusak.
- Kesalahan prosedur praktikum.
- Pemanasan kurang optimal.
- Waktu reaksi terlalu singkat.
- Terbentuk hemiasetal.
- Terbentuk asetal.
- Adanya pengotor dalam sampel.
""")

# ===================== KETERBATASAN =====================
elif menu == "Keterbatasan":

    st.title("⚠️ Keterbatasan Metode")

    st.markdown("""
### Hemiasetal

Hemiasetal terbentuk ketika aldehid atau keton
bereaksi dengan alkohol.

Akibatnya gugus karbonil dapat tersamarkan sehingga
uji identifikasi menjadi kurang akurat.
""")

    st.markdown("""
### Asetal

Asetal merupakan hasil reaksi lanjutan hemiasetal.

Pada kondisi ini gugus karbonil tidak lagi mudah
terdeteksi oleh pereaksi identifikasi.
""")

# ===================== APLIKASI =====================
elif menu == "Aplikasi":

    st.title("🏭 Aplikasi Aldehid dan Keton")

    st.subheader("Aldehid")

    st.markdown("""
- Formaldehid sebagai pengawet.
- Industri resin.
- Industri plastik.
- Desinfektan.
""")

    st.subheader("Keton")

    st.markdown("""
- Aseton sebagai pelarut.
- Industri kosmetik.
- Industri farmasi.
- Sintesis senyawa organik.
""")
