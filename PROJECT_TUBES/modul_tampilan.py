import modul_hitung

LEBAR = 60          # lebar tampilan menu
LEBAR_TABEL = 75    # lebar tampilan tabel


def garis(karakter="=", lebar=LEBAR):
    print(karakter * lebar)


# cetak judul di tengah, diapit garis
def tampilan_judul(teks):
    garis("=")
    print(teks.center(LEBAR))
    garis("=")


# rata kiri: potong jika terlalu panjang, tambah spasi jika kurang
def rata_kiri(teks, lebar):
    if len(teks) > lebar:
        teks = teks[0:lebar]
    return teks + " " * (lebar - len(teks))


# dashboard pengingat: terlambat, hari ini, dan 1-3 hari lagi
def tampilan_dashboard(data):
    terlambat, hari_ini_list, mendekat = modul_hitung.kelompokkan_pengingat(data)

    garis("=")
    print(f"CAPYCAYYE SI PENGINGAT TUGAS KAMU - {modul_hitung.hari_ini()}")
    garis("=")

    if len(data) == 0:
        print("Belum ada tugas kamu nih. Tambah lewat menu 2")
    elif len(terlambat) + len(hari_ini_list) + len(mendekat) == 0:
        print("Aman, kamu belum ada tugas yang mendekati deadline.")
    else:
        if len(terlambat) > 0:
            print(f" [!] TUGAS KAMU SUDAH TERLAMBAT ({len(terlambat)})")
            for t in terlambat:
                sisa = modul_hitung.hitung_deadline(t[2])
                print(f"     - {t[0]} ({modul_hitung.teks_sisa(sisa)})")
        if len(hari_ini_list) > 0:
            print(f" [!] TUGAS KAMU HARUS SELESAI HARI INI ({len(hari_ini_list)})")
            for t in hari_ini_list:
                print(f"     - {t[0]}")
        if len(mendekat) > 0:
            print(f" [!] SELESAIKAN TUGAS KAMU DALAM 3 HARI ({len(mendekat)})")
            for t in mendekat:
                print(f"     - {t[0]}")
    garis("=")


# tampilkan daftar tugas dalam bentuk tabel
def tampilan_tabel(data):
    print(rata_kiri("No", 4) + rata_kiri("Tugas", 22) + rata_kiri("Kategori", 12)
          + rata_kiri("Deadline", 12) + rata_kiri("Prioritas", 11) + "Status")
    garis("-", LEBAR_TABEL)
    for i in range(len(data)):
        t = data[i]
        if t[4] == "Selesai":
            status = "SELESAI"
        else:
            status = modul_hitung.tentukan_urgensi(modul_hitung.hitung_deadline(t[2]))
        nama = t[0]
        if len(nama) > 20:
            nama = nama[0:20]
        print(rata_kiri(f"{i + 1}", 4) + rata_kiri(nama, 22) + rata_kiri(t[1], 12)
              + rata_kiri(t[2], 12) + rata_kiri(t[3], 11) + status)


# progress bar sederhana, contoh: [########------------] 40%
def progress_bar(persen, panjang=20):
    isi = int(persen / 100 * panjang)
    return "[" + "#" * isi + "-" * (panjang - isi) + f"] {persen:.0f}%"
