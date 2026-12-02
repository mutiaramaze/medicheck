from modul import modul
from features.start_diagnose import start_diagnose
from features.show_history import show_history
from features.statistics import analisis_pandas

aktif = True

while aktif:
    modul.garis2()
    print("MEDICHECK - SISTEM DIAGNOSA PENYAKIT")
    modul.garis2()
    print("1. Mulai Diagnosa Penyakit Baru")
    print("2. Lihat Riwayat Pemeriksaan Pasien")
    print("3. Analisis Statistik")
    print("4. Keluar")

    menu = input("Pilih menu (1-4): ")

    if menu == "1":
        start_diagnose()
    elif menu == "2":
        show_history()
    elif menu == "3":
        analisis_pandas()
    elif menu == "4":
        print()
        print("Program ditutup. Semoga sehat selalu!")
        aktif = False
    else:
        print("[!] Pilihan menu tidak tersedia. Masukkan angka 1-4.")
