#modul penanganan file, perhitungan, dan tampilan
import modul_file as mf
import modul_hitung as mh 
import modul_tampilan as mv 

#fungsi bantu
def pilihan_menu(judul, daftar, default, pesan=''):
    """Tampilkan pilihan bernomor, kembalikan item yang dipilih. Jika input kosong -> default (tanpa pesan). Jika salah -> default + pesan."""
    print(judul)
    for i in range(len(daftar)):
        print(f" {i+1}. {daftar[i]}")
    pilih = input ("Pilih nomor : ").strip()

    if pilih == "":
        return default
    if pilih.isdigit() and 1 <= int(pilih) <= len(daftar):
        return daftar[int(pilih) - 1]
    print("Pilihan tidak valid.")
    return default

def pilih_nomor(daftar):
    """Minta nomor tugas. Kembalikan index list, atau -1 jika tidak valid."""
    nomor = input("Nomor tugas : ").strip()
    if nomor.isdigit() and 1 <= int(nomor) <= len(daftar):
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
    nama = nama.replace("|", "-")

    kategori = pilihan_menu("Kategori:", mh.daftar_kategori, "Lainnya")

    deadline = input("Deadline (DD-MM-YYYY) : ").strip()
    if not mh.tanggal_valid(deadline):
        print("Format tanggal salah. Contoh: (17-12-2026)")
        return
    prioritas = pilihan_menu("Prioritas:", mh.daftar_prioritas, "Sedang")
    data.append([nama, kategori, deadline, prioritas, "Belum"])
    mf.simpan_tugas(data)
    print("Tugas berhasil ditambahkan!")

#menu 3 lihat (READ)
def menu_lihat(data):
    print("\n DAFTAR TUGAS KAMU")
    if len(data) == 0:
        print("Kamu belum ada tugas.")
        return

    print("Urutkan berdasarkan: 1.Deadline 2.Prioritas")
    urut = input("Pilih (Enter = Deadline) : ").strip()
    if urut == "2":
        mh.urutan_prioritas(data)
    else:
        mh.urutan_deadline(data)
    mv.tampilan_tabel(data)

#menu 4 cari/filter tugas
def menu_cari(data):
    print("\n CARI TUGAS KAMU")
    print("1. Belum selesai")
    print("2. Selesai")
    print("3. Berdasarkan kategori")
    print("4. Berdasarkan prioritas")
    print("5. Berdasarkan kata kunci")
    pilih = input("Pilih (1/2/3/4/5) : ").strip()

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
        kat = pilihan_menu("Kategori:", mh.daftar_kategori, "")
        if kat == "":
            return
        for t in data:
            if t[1] == kat:
                hasil.append(t)
    elif pilih == "4":
        pri = pilihan_menu("Prioritas:", mh.daftar_prioritas, "")
        if pri == "":
            return
        for t in data:
            if t[3] == pri:
                hasil.append(t)
    elif pilih == "5":
        kw = input("Kata kunci : ").strip().lower()
        for t in data:
            if kw in t[0].lower():
                hasil.append(t)
    else:
        print("Pilihan kamu tidak valid!")
        return

    if len(hasil) == 0:
        print("Tidak ada tugas yang sesuai kriteria.")
    else:
        mh.urutan_deadline(hasil)
        mv.tampilan_tabel(hasil)
        print(f"Tugas sesuai kriteria: {len(hasil)}")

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

    mh.urutan_deadline(belum)
    mv.tampilan_tabel(belum)
    idx = pilih_nomor(belum)
    if idx == -1:
        return

    belum[idx][4] = "Selesai"
    mf.simpan_tugas(data)
    print(f"'{belum[idx][0]}' ditandai selesai.")

#menu 6 edit (UPDATE)
def menu_edit(data):
    print("\n EDIT TUGAS KAMU")
    if len(data) == 0:
        print("Belum ada tugas.")
        return
    mh.urutan_deadline(data)
    mv.tampilan_tabel(data)

    idx = pilih_nomor(data)
    if idx == -1:
        return

    t = data[idx]
    print("(bisa kosongkan lalu Enter jika tidak ingin mengubahnya)")
     
    nama_baru = input(f"Nama [{t[0]}] : ").strip()
    if nama_baru != "":
        t[0] = nama_baru.replace("|", "-")

    t[1] = pilihan_menu(f"Kategori [{t[1]}]:", mh.daftar_kategori, t[1])

    deadline_baru = input(f"Deadline [{t[2]}] : ").strip()
    if deadline_baru != "":
        if mh.tanggal_valid(deadline_baru):
            t[2] = deadline_baru
        else:
            print("Format tanggal salah, deadline tidak dapat diubah.")

    t[3] = pilihan_menu(f"Prioritas [{t[3]}]:", mh.daftar_prioritas, t[3])

    status_lama = t[4]
    status_baru = input(f"Status saat ini: {status_lama}\nUbah ke (Belum/Selesai, Enter = tetap): ").strip().capitalize()
    
    if status_baru.strip() == "Belum" or status_baru == "Selesai":
        t[4] = status_baru
    elif status_baru != "":
        print("Pilihan tidak valid, status tidak diubah.")

    mf.simpan_tugas(data)
    print("Tugas berhasil diubah!")
    
#menu 7 hapus (DELETE)
def menu_hapus(data):
    print("\n HAPUS TUGAS KAMU")
    if len(data) == 0:
        print("Belum ada tugas kamu.")
        return
    mh.urutan_deadline(data)
    mv.tampilan_tabel(data)

    idx = pilih_nomor(data)
    if idx == -1:
        return

    yakin = input("Hapus '{data[idx][0]}' ? (y/n)").strip().lower()
    if yakin == "y":
        data.pop(idx)
        mf.simpan_tugas(data)
        print("Tugas kamu dihapus.")
    else:
        print("Dibatalkan.")

#menu 8 statistik tugas
def menu_statistik(data):
    print("\n PROGRES TUGAS KAMU")
    if len(data) == 0:
        print("Belum ada tugas kamu nih.")
        return

    selesai, belum, telat, skor = mh.hitung_statistik(data)
    print(f"Total tugas     : {len(data)}")
    print(f"Selesai         : {selesai}")
    print(f"Belum selesai   : {belum}")
    print(f"Telat           : {telat}")
    print(f"Progres         : {mv.progress_bar(skor)}")

    print("\nPer kategori (Selesai/total):")
    for k in mh.hitung_kategori(data):
        if k[1] > 0:
            print(f" {k[0]:<12}: {k[2]}/{k[1]}")

    if skor >= 80:
        print("\nWOW, kamu disiplin!")
    elif skor >= 50:
        print("\nDikit lagi selesai, semangat!")
    else:
        print("\nAyo nyicil dan selesaikan satu per satu.")

#program utama
def main():
    data = mf.baca_tugas()
    mv.tampilan_tabel(data)

    while True:
        print()
        mv.tampilan_judul("TUGASKU - DO IT NOW")
        print("1. Dashboard pengingat")
        print("2. Tambah tugas")
        print("3. Lihat semua tugas")
        print("4. Cari tugas")
        print("5. Tandai tugas selesai")
        print("6. Edit tugas")
        print("7. Hapus tugas")
        print("8. Progres tugas")
        print("0. Keluar")

        pilihan = input("Pilih menu : ").strip()

        if pilihan == "1":
            print()
            mv.tampilan_dashboard(data)
        elif pilihan == "2":
            menu_tambah(data)
        elif pilihan == "3":
            menu_lihat(data)
        elif pilihan == "4":
            menu_lihat(data)
        elif pilihan == "5":
            menu_selesai(data)
        elif pilihan == "6":
            menu_edit(data)
        elif pilihan == "7":
            menu_hapus(data)
        elif pilihan == "8":
            menu_statistik(data)
        elif pilihan == 0:
            print("Sampai bertemu lagi. Jangan lupa kerjakan tugasmu.")
            break
        else:
            print("Pilihan tidak ada. Silahkan coba lagi.")

main()