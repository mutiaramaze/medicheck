from dummy.data_medis import riwayat_diagnosa


def analisis_pandas():
  print()
  print("--- ANALISIS STATISTIK DATA PASIEN ---")

  if len(riwayat_diagnosa) == 0:
    print("[!] Belum ada data pasien yang diperiksa.")
    return

import pandas as pd

df = pd.DataFrame(riwayat_diagnosa)

# kolom biar rapi
kolom = ["nama", "umur", "suhu_tubuh", "diagnosa"]
tabel_rapi = df[kolom].to_string(index=False)

print("Tabel Rekam Medis:")
print(tabel_rapi)

# statistik
total_pasien = len(df)
rata_suhu = round(df["suhu_tubuh"].mean(), 1)
penyakit_terbanyak = df["diagnosa"].mode()[0]

print()
print("Statistik Pemeriksaan:")
print("- Total Pasien Diperiksa :", total_pasien, "orang")
print("- Rata-rata Suhu Tubuh   :", rata_suhu, "°C")
print("- Indikasi Terbanyak     :", penyakit_terbanyak)

# nyimpen ke excel
nama_file = "rekam medis diagnosa.xlsx"
df.to_excel(nama_file, index=False)
print("Data berhasil diekspor ke file", nama_file)