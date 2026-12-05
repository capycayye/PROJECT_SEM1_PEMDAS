#modul penanganan file, perhitungan, dan tampilan
import modul_file 
import modul_hitung 
import modul_tampilan  

#fungsi bantu
#Tampilkan pilihan bernomor, kembalikan item yang dipilih. Jika input kosong -> default (tanpa pesan). Jika salah -> default + pesan.
def pilihan_menu(judul, daftar, default, pesan=''):
    print(judul)
    for i in range(len(daftar)):
        print(f" {i+1}. {daftar[i]}")
    pilih = input ("Pilih nomor : ")

    if pilih == "":
        return default
    if modul_hitung.semua_angka(pilih):
        if int(pilih) and 1 <= int(pilih) <= len(daftar):
            return daftar[int(pilih) - 1]
    print("Pilihan tidak valid.")
    return default

#Minta nomor tugas. Kembalikan index list, atau -1 jika tidak valid.
def pilih_nomor(daftar):
    nomor = input("Nomor tugas : ")
    if modul_hitung.semua_angka(nomor):
        if int(nomor) and  1 <= int(nomor) <= len(daftar):
            return int(nomor) - 1
    print("Nomor tidak valid.")
    return -1

#menu tambah tugas (CREATE)
def menu_tambah(data):
    print("\nTAMBAH TUGAS")
    nama = input("Nama tugas : ").strip()
    if nama == "":
        print("Nama tugas tidak boleh kosong ya!")
        return

    kategori = pilihan_menu("Kategori:", modul_hitung.daftar_kategori, "Lainnya")

    deadline = input("Deadline (DD-MM-YYYY) : ")
    if not modul_hitung.tanggal_valid(deadline):
        print("Format tanggal salah. Contoh: (03-12-2026)")
        return
    
    prioritas = pilihan_menu("Prioritas:", modul_hitung.daftar_prioritas, "Sedang")
    data.append([nama, kategori, deadline, prioritas, "Belum"])
    modul_file.simpan_tugas(data)
    print("Tugas berhasil ditambahkan!")

#menu 3 lihat (READ)
def menu_lihat(data):
    print("\n DAFTAR TUGAS KAMU")
    if len(data) == 0:
        print("Kamu belum ada tugas.")
        return

    print("Urutkan berdasarkan: 1.Deadline 2.Prioritas")
    urut = input("Pilih (Enter = Deadline): ")
    if urut == "2":
        modul_hitung.urutan_prioritas(data)
    else:
        modul_hitung.urutan_deadline(data)
    modul_tampilan.tampilan_tabel(data)

#menu 4 cari/filter tugas
def menu_cari(data):
    print("\n CARI TUGAS KAMU")
    print("1. Belum selesai")
    print("2. Selesai")
    print("3. Berdasarkan kategori")
    print("4. Berdasarkan prioritas")
    print("5. Berdasarkan kata kunci")
    pilih = input("Pilih: ")

    hasil = []
    if pilih == "1":
        for t in data:
            if t[4] == "Belum":
                hasil.append(t)
    elif pilih == "2":
        for t in data:
            if t[4] == "Selesai":
                hasil.append(t)
    elif pilih == "3":
        kat = pilihan_menu("Kategori:", modul_hitung.daftar_kategori, "")
        if kat == "":
            return
        for t in data:
            if t[1] == kat:
                hasil.append(t)
    elif pilih == "4":
        pri = pilihan_menu("Prioritas:", modul_hitung.daftar_prioritas, "")
        if pri == "":
            return
        for t in data:
            if t[3] == pri:
                hasil.append(t)
    elif pilih == "5":
        kata = input("Kata kunci : ").lower()
        if kata == "":
            print("Kata kunci tidak boleh kosong.")
            return
        for t in data:
            if t[0].lower().count(kata) > 0:
                hasil.append(t)
    else:
        print("Pilihan kamu tidak valid!")
        return

    if len(hasil) == 0:
        print("Tidak ada tugas yang cocok.")
    else:
        modul_hitung.urutan_deadline(hasil)
        modul_tampilan.tampilan_tabel(hasil)
        print(f"Ditemukan {len(hasil)} tugas.")

#menu 5 tandai selesai
def menu_selesai(data):
    print("\n TANDAI TUGAS SELESAI")
    belum = []
    for t in data:
        if t[4] == "Belum":
            belum.append(t)

    if len(belum) == 0:
        print("Kamu belum ada tugas yang menunggu. Mantap!")
        return

    modul_hitung.urutan_deadline(belum)
    modul_tampilan.tampilan_tabel(belum)
    idx = pilih_nomor(belum)
    if idx == -1:
        return

    belum[idx][4] = "Selesai"
    modul_file.simpan_tugas(data)
    print(f"'{belum[idx][0]}' ditandai selesai.")

#menu 6 edit (UPDATE)
def menu_edit(data):
    print("\n--- EDIT TUGAS ---")
    if len(data) == 0:
        print("Belum ada tugas.")
        return
    modul_hitung.urutan_deadline(data)
    modul_tampilan.tampilan_tabel(data)

    idx = pilih_nomor(data)
    if idx == -1:
        return

    t = data[idx]
    print("(kosongkan lalu Enter jika tidak ingin mengubah)")

    nama_baru = input(f"Nama [{t[0]}] : ")
    if nama_baru != "":
        t[0] = nama_baru

    t[1] = pilihan_menu(f"Kategori [{t[1]}]:", modul_hitung.daftar_kategori, t[1])

    deadline_baru = input(f"Deadline [{t[2]}] : ")
    if deadline_baru != "":
        if modul_hitung.tanggal_valid(deadline_baru):
            t[2] = deadline_baru
        else:
            print("Format tanggal salah, deadline tidak diubah.")

    t[3] = pilihan_menu(f"Prioritas [{t[3]}]:", modul_hitung.daftar_prioritas, t[3])

    status_lama = t[4]
    status_baru = input(f"Status saat ini: {status_lama}\nUbah ke (Belum/Selesai, Enter = tetap) : ").capitalize()
    if status_baru == "Belum" or status_baru == "Selesai":
        t[4] = status_baru
    elif status_baru != "":
        print("Pilihan tidak valid, status tidak diubah.")

    modul_file.simpan_tugas(data)
    print("Tugas berhasil diubah!")

#menu 7 hapus (DELETE)
def menu_hapus(data):
    print("\n--- HAPUS TUGAS ---")
    if len(data) == 0:
        print("Belum ada tugas.")
        return
    modul_hitung.urutan_deadline(data)
    modul_tampilan.tampilan_tabel(data)

    idx = pilih_nomor(data)
    if idx == -1:
        return

    yakin = input(f"Hapus '{data[idx][0]}'? (y/n) : ").lower()
    if yakin == "y":
        data.pop(idx)
        modul_file.simpan_tugas(data)
        print("Tugas dihapus.")
    else:
        print("Dibatalkan.")

#menu 8 statistik tugas
def menu_progres(data):
    print("\n--- PROGRES TUGAS ---")
    if len(data) == 0:
        print("Belum ada tugas.")
        return

    selesai, belum, terlambat, skor = modul_hitung.hitung_statistik(data)
    print(f"Total tugas   : {len(data)}")
    print(f"Selesai       : {selesai}")
    print(f"Belum selesai : {belum}")
    print(f"Terlambat     : {terlambat}")
    print(f"Progres       : {modul_tampilan.progress_bar(skor)}")

    print("\nPer kategori (selesai/total):")
    for k in modul_hitung.hitung_kategori(data):
        if k[1] > 0:
            print(f"  {modul_tampilan.rata_kiri(k[0], 12)}: {k[2]}/{k[1]}")

    if skor >= 80:
        print("\nKeren, kamu disiplin!")
    elif skor >= 50:
        print("\nLumayan, tingkatkan lagi.")
    else:
        print("\nAyo mulai selesaikan satu per satu.")

#program utama
def main():
    data = modul_file.baca_tugas()      # muat data dari tugas.txt saat program mulai
    modul_hitung.atur_hari_ini()        # pengguna mengisi tanggal hari ini
    print()
    modul_tampilan.tampilan_dashboard(data)

    while True:
        print()
        modul_tampilan.tampilan_judul("TUGASMU, TANGGUNG JAWABMU...")
        print("1. Papan pengingat")
        print("2. Tambah tugas")
        print("3. Lihat semua tugas")
        print("4. Cari / filter tugas")
        print("5. Tandai tugas selesai")
        print("6. Edit tugas")
        print("7. Hapus tugas")
        print("8. Progres tugas")
        print("0. Keluar")

        pilihan = input("Pilih menu : ")

        if pilihan == "1":
            print()
            modul_tampilan.tampilan_dashboard(data)
        elif pilihan == "2":
            menu_tambah(data)
        elif pilihan == "3":
            menu_lihat(data)
        elif pilihan == "4":
            menu_cari(data)
        elif pilihan == "5":
            menu_selesai(data)
        elif pilihan == "6":
            menu_edit(data)
        elif pilihan == "7":
            menu_hapus(data)
        elif pilihan == "8":
            menu_progres(data)
        elif pilihan == "0":
            print("Sampai jumpa! Jangan lupa kerjakan tugasmu.")
            break
        else:
            print("Pilihan tidak ada. Coba lagi.")


main()