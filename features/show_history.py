from dummy.data_medis import riwayat_diagnosa

def show_history():
    print()
    print("LOG RIWAYAT DIAGNOSA PASIEN")

    if len(riwayat_diagnosa) == 0:
        print("Belum ada data pasien yang diperiksa.")
        print()
        return

    for pasien in riwayat_diagnosa:
      print(
          "Nama:", pasien["nama"],
          "| Umur:", pasien["umur"],
          "| Suhu Tubuh:", pasien["suhu_tubuh"], "°C",
      )
      print("Gejala yang dialami:")
      for gejala in pasien["gejala"]:
        print("-", gejala)
      print("Diagnosa:", pasien["diagnosa"])
      print("-" * 30)