import time 
from dummy.data_medis import diagnosa, gejala, medic_disclaimer, riwayat_diagnosa
from modul import modul


def start_diagnose():
  modul.garis2()
  print("FORMULIR SKRINNING & DIAGNOSA PASIEN")
  modul.garis2()

  nama = input("Nama Lengkap Pasien: ")
  while not nama:
    print("[!] Nama tidak boleh kosong. Silakan masukkan nama pasien.")
    nama = input("Nama Lengkap Pasien: ")

  while True:
    try:
      umur = int(input("Umur (tahun): "))
      break
    except ValueError:
      print("[!] Input tidak valid. Umur harus berupa angka.")

  while True:
    try:
      suhu_tubuh = float(input("Suhu Tubuh (°C): "))
      break
    except ValueError:
      print("[!] Input tidak valid. Suhu tubuh harus berupa angka")

  print("--- PEMERIKSAAN GEJALA ---")
  print("Jawab pertanyaan berikut sesuai kondisi yang dirasakan:")

  gejala_pasien = []
  nomor = 1

  for item_gejala in gejala:
    while True:
      jawab = input(str(nomor) + ". Apakah mengalami " + item_gejala + "? (y/t): ").lower()

      if jawab == "y":
        gejala_pasien.append(item_gejala)
        break
      elif jawab == "t":
        break
      else:
        print("[!] Input salah. Ketik 'y' untuk Ya atau 't' untuk Tidak.")

    nomor = nomor + 1

  print()
  print("Menganalisis kombinasi gejala dan suhu tubuh...")
  time.sleep(1)

# proses pencocokan penyakit
  penyakit_terbaik = "Observasi Umum (Gejala Campuran)"
  skor_tertinggi = 0.0

  if len(gejala_pasien) == 0:
    if suhu_tubuh >= 37.5:
      penyakit_terbaik = "Demam Ringan Tanpa Gejala Spesifik"
      skor_tertinggi = 100.0
      urgensi = "WASPADA (Pantau Suhu & Perbanyak Minum)"
    else:
      penyakit_terbaik = "Kondisi Sehat / Fit"
      skor_tertinggi = 100.0
      urgensi = "NORMAL (Tidak Diperlukan Tindakan Medis)"
  else:
    for nama_penyakit, daftar_ciri in diagnosa.items():
      jumlah_cocok = 0
      for ciri in daftar_ciri:
        if ciri in gejala_pasien:
          jumlah_cocok += 1

      persentase = (jumlah_cocok / len(daftar_ciri)) * 100
      if persentase > skor_tertinggi:
        skor_tertinggi = persentase
        penyakit_terbaik = nama_penyakit

    # tingkat urgensi
    if suhu_tubuh >= 39.0 or (
        penyakit_terbaik == "Demam Berdarah (DBD)" and skor_tertinggi >= 75.0
    ):
      urgensi = "TINGGI (Segera ke Dokter / IGD)"
    elif skor_tertinggi >= 50.0 or suhu_tubuh >= 37.8:
      urgensi = "SEDANG (Disarankan Konsultasi Dokter)"
    else:
      penyakit_terbaik = "Kelelahan / Infeksi Ringan"
      urgensi = "RENDAH (Perawatan Mandiri di Rumah)"

  skor_akhir = round(skor_tertinggi, 1)

# data di simpan
  riwayat_diagnosa.append({
      "nama": nama,
      "umur": umur,
      "suhu_tubuh": suhu_tubuh,
      "gejala": gejala_pasien,
      "diagnosa": penyakit_terbaik,
  })

  # output diagnose
  print()
  modul.garis2()
  print("HASIL DIAGNOSA AWAL" )
  modul.garis2()
  print("Nama / Umur      :", nama, "(", umur, "tahun )")
  print("Suhu Tubuh       :", suhu_tubuh, "°C")
  print("Gejala Terdeteksi:", len(gejala_pasien), "gejala")
  print("Indikasi Penyakit:", penyakit_terbaik, "(", skor_akhir, "% )")
  print("Tingkat Urgensi  :", urgensi)
  print("-" * 50)
  print(medic_disclaimer)
  modul.garis2()