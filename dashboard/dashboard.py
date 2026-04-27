import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# =========================
# Load Data
# =========================
st.set_page_config(
    page_title="Bike Sharing Dashboard",
    layout="wide"
)

st.title("🚲 Bike Sharing Dashboard")
st.write("Dashboard ini menampilkan hasil analisis penyewaan sepeda berdasarkan musim, cuaca, hari kerja, dan pola jam.")

df = pd.read_csv("dashboard/main_data.csv")

# =========================
# Sidebar
# =========================
st.sidebar.header("Filter Data")

season_options = df["season_hour"].unique()
selected_season = st.sidebar.multiselect(
    "Pilih Musim",
    options=season_options,
    default=season_options
)

weather_options = df["weathersit_hour"].unique()
selected_weather = st.sidebar.multiselect(
    "Pilih Kondisi Cuaca",
    options=weather_options,
    default=weather_options
)

filtered_df = df[
    (df["season_hour"].isin(selected_season)) &
    (df["weathersit_hour"].isin(selected_weather))
]

# =========================
# Metric
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Penyewaan", int(filtered_df["cnt_hour"].sum()))

with col2:
    st.metric("Rata-rata Penyewaan per Jam", round(filtered_df["cnt_hour"].mean(), 2))

with col3:
    st.metric("Total Registered User", int(filtered_df["registered_hour"].sum()))

# =========================
# Visualisasi 1: Musim
# =========================
st.subheader("Rata-rata Penyewaan Berdasarkan Musim")

season_df = filtered_df.groupby("season_hour")["cnt_hour"].mean().reset_index()

fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(data=season_df, x="season_hour", y="cnt_hour", ax=ax)
ax.set_title("Rata-rata Penyewaan Sepeda Berdasarkan Musim")
ax.set_xlabel("Musim")
ax.set_ylabel("Rata-rata Penyewaan")
st.pyplot(fig)

# =========================
# Visualisasi 2: Cuaca
# =========================
st.subheader("Rata-rata Penyewaan Berdasarkan Kondisi Cuaca")

weather_df = filtered_df.groupby("weathersit_hour")["cnt_hour"].mean().reset_index()

fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(data=weather_df, x="weathersit_hour", y="cnt_hour", ax=ax)
ax.set_title("Rata-rata Penyewaan Berdasarkan Cuaca")
ax.set_xlabel("Kondisi Cuaca")
ax.set_ylabel("Rata-rata Penyewaan")
st.pyplot(fig)

# =========================
# Visualisasi 3: Working Day
# =========================
st.subheader("Registered User: Hari Kerja vs Weekend")

workingday_df = filtered_df.groupby("workingday_hour")["registered_hour"].mean().reset_index()

fig, ax = plt.subplots(figsize=(7, 5))
sns.barplot(data=workingday_df, x="workingday_hour", y="registered_hour", ax=ax)
ax.set_title("Registered User: Working Day vs Weekend")
ax.set_xlabel("Kategori Hari")
ax.set_ylabel("Rata-rata Registered User")
st.pyplot(fig)

# =========================
# Visualisasi 4: Pola Jam
# =========================
st.subheader("Pola Penyewaan Sepeda per Jam")

hourly_df = filtered_df.groupby("hr")["cnt_hour"].mean().reset_index()

fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(data=hourly_df, x="hr", y="cnt_hour", marker="o", ax=ax)
ax.set_title("Pola Penyewaan Sepeda per Jam")
ax.set_xlabel("Jam")
ax.set_ylabel("Rata-rata Penyewaan")
ax.grid(True)
st.pyplot(fig)

# =========================
# Insight
# =========================
st.subheader("Insight")

st.markdown("""
- Penyewaan sepeda tertinggi cenderung terjadi pada musim Fall dan Summer.
- Cuaca cerah menghasilkan rata-rata penyewaan tertinggi, sedangkan hujan menurunkan jumlah penyewaan.
- Registered user lebih aktif pada hari kerja dibandingkan weekend.
- Pola penyewaan per jam menunjukkan puncak pada pagi dan sore hari, yang mengindikasikan penggunaan untuk commuting.
""")