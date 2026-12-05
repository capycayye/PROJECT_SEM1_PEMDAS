daftar_kategori = ['Kuliah', 'Kerjaan', 'Organisasi', 'Pribadi', 'Volunteer', 'Lainnya']
daftar_prioritas = ['Tinggi', 'Sedang', 'Rendah']

ANGKA = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
BULAN_HARI = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
hari_ini_teks = ''


# cek apakah teks hanya berisi angka dan tidak kosong
def semua_angka(teks):
    if len(teks) == 0:
        return False
    for huruf in teks:
        if huruf not in ANGKA:
            return False
    return True


# aturan tahun kabisat (Praktikum 3, soal 3)
def tahun_kabisat(tahun):
    if tahun % 400 == 0:
        return True
    elif tahun % 100 == 0:
        return False
    elif tahun % 4 == 0:
        return True
    else:
        return False


# jumlah hari dalam satu bulan
def hari_dalam_bulan(bulan, tahun):
    if bulan == 2 and tahun_kabisat(tahun):
        return 29
    return BULAN_HARI[bulan - 1]


# ubah 'DD-MM-YYYY' jadi list [hari, bulan, tahun]; list kosong jika format salah
def pecah_tanggal(teks):
    if len(teks) != 10:
        return []
    if teks[2] != '-' or teks[5] != '-':
        return []

    h = teks[0:2]
    b = teks[3:5]
    t = teks[6:10]

    if not (semua_angka(h) and semua_angka(b) and semua_angka(t)):
        return []

    hari = int(h)
    bulan = int(b)
    tahun = int(t)

    if tahun < 1900 or tahun > 2100:
        return []
    if bulan < 1 or bulan > 12:
        return []
    if hari < 1 or hari > hari_dalam_bulan(bulan, tahun):
        return []
    return [hari, bulan, tahun]


# cek format tanggal DD-MM-YYYY (hasilnya True/False)
def tanggal_valid(tanggal):
    hasil = pecah_tanggal(tanggal)
    if len(hasil) == 0:
        return False
    else:
        return True


# nomor hari sejak 1-1-1900, untuk membandingkan dua tanggal
def nomor_hari(teks):
    d = pecah_tanggal(teks)
    if len(d) == 0:
        return 0                     # tanggal rusak di file: jangan sampai error
    total = 0
    for th in range(1900, d[2]):
        if tahun_kabisat(th):
            total += 366
        else:
            total += 365
    for b in range(1, d[1]):
        total += hari_dalam_bulan(b, d[2])
    total += d[0]
    return total


# tanggal hari ini (diisi pengguna lewat atur_hari_ini)
def hari_ini():
    return hari_ini_teks


# dipanggil sekali saat program mulai; pengguna mengisi tanggal hari ini
def atur_hari_ini():
    global hari_ini_teks
    while True:
        teks = input('Masukkan tanggal hari ini (DD-MM-YYYY, contoh 03-12-2026) : ')
        if tanggal_valid(teks):
            hari_ini_teks = teks
            break
        print('Format tanggal salah. Contoh: 03-12-2026')


# sisa hari menuju deadline dari hari ini (negatif = terlambat)
def hitung_deadline(deadline):
    return nomor_hari(deadline) - nomor_hari(hari_ini())


# tentukan level urgensi dari sisa hari (SELECTION)
def tentukan_urgensi(sisa):
    if sisa < 0:
        return 'TERLAMBAT'
    elif sisa <= 2:
        return 'INI URGENT'
    elif sisa <= 6:
        return 'PERLU DIPERHATIKAN'
    else:
        return 'AMAN'


# ubah angka sisa hari menjadi kalimat
def teks_sisa(sisa):
    if sisa < 0:
        return f'Kamu terlambat {abs(sisa)} hari'
    elif sisa == 0:
        return 'KERJAKAN HARI INI!'
    else:
        return f'Jangan ditunda, kerjakan sekarang! Sisa {sisa} hari'


# ubah prioritas menjadi angka agar bisa dibandingkan
def nilai_prioritas(prioritas):
    if prioritas == 'Tinggi':
        return 1
    elif prioritas == 'Sedang':
        return 2
    else:
        return 3


# urutkan berdasarkan deadline terdekat (perulangan bersarang + tukar posisi)
def urutan_deadline(data):
    n = len(data)
    for i in range(n):
        for j in range(i + 1, n):
            if nomor_hari(data[j][2]) < nomor_hari(data[i][2]):
                temp = data[i]
                data[i] = data[j]
                data[j] = temp


# urutkan berdasarkan prioritas; jika sama, deadline terdekat dulu
def urutan_prioritas(data):
    n = len(data)
    for i in range(n):
        for j in range(i + 1, n):
            p_i = nilai_prioritas(data[i][3])
            p_j = nilai_prioritas(data[j][3])
            if p_j < p_i or (p_j == p_i and nomor_hari(data[j][2]) < nomor_hari(data[i][2])):
                temp = data[i]
                data[i] = data[j]
                data[j] = temp


# kelompokkan tugas BELUM selesai: terlambat, hari ini, mendekat (1-3 hari)
def kelompokkan_pengingat(data):
    terlambat = []
    hari_ini_list = []
    mendekat = []
    for t in data:
        if t[4] == 'Selesai':
            continue
        sisa = hitung_deadline(t[2])
        if sisa < 0:
            terlambat.append(t)
        elif sisa == 0:
            hari_ini_list.append(t)
        elif sisa <= 3:
            mendekat.append(t)
    return terlambat, hari_ini_list, mendekat


# jumlah selesai, belum, terlambat, dan skor konsistensi (persen)
def hitung_statistik(data):
    selesai = 0
    belum = 0
    terlambat = 0
    for t in data:
        if t[4] == 'Selesai':
            selesai += 1
        else:
            belum += 1
            if hitung_deadline(t[2]) < 0:
                terlambat += 1
    total = len(data)
    if total > 0:
        skor = selesai / total * 100
    else:
        skor = 0
    return selesai, belum, terlambat, skor


# list [kategori, total, selesai] untuk tiap kategori
def hitung_kategori(data):
    hasil = []
    for kat in daftar_kategori:
        total = 0
        selesai = 0
        for t in data:
            if t[1] == kat:
                total += 1
                if t[4] == 'Selesai':
                    selesai += 1
        hasil.append([kat, total, selesai])
    return hasil