from datetime import date, datetime

daftar_kategori = ['Kuliah', 'Kerjaan', 'Organisasi', 'Pribadi', 'Volunteer', 'Lainnya']
daftar_prioritas = ['Tinggi', 'Sedang', 'Rendah']

def hari_ini():
    '''Tanggal hari ini  dalam formatm DD-MM-YYYY'''
    return datetime.now().strftime('%d-%m-%Y')

def tanggal_valid(tanggal):
    '''Cek format tanggal DD-MM-YYYY'''
    try:
        datetime.strptime(tanggal, '%d-%m-%Y')
        return True
    except ValueError:
        return False

def hitung_deadline(deadline):
    '''Menghitung sisa hari menuju deadline dari tanggal hari ini. (negatif = terlambat)'''
    tgl = datetime.strptime(deadline, '%d-%m-%Y')
    selisih = tgl.date() - datetime.now().date()
    return selisih.days

def tentukan_urgensi(sisa):
    '''Tentukan level urgensi dari sisa hari (SELECTION)'''
    if sisa < 0:
        return 'TERLAMBAT'
    elif sisa <= 2:
        return 'INI URGENT'
    elif sisa <= 6:
        return 'PERLU DIPERHATIKAN'
    else:
        return 'AMAN'

def teks_sisa(sisa):
    '''Ubah angka sisa hari menjadi kalimat.'''
    if sisa < 0:
        return f'Kamu terlambat {abs(sisa)}'
    elif sisa == 0:
        return 'KERJAKAN HARI INI!'
    else:
        return f'Jangan ditunda, kerjakan sekarang! Sisa {sisa}'

def nilai_prioritas(prioritas):
    '''Ubah prioritas menjadi angka agar bisa diurutkan.'''
    if prioritas == 'Tinggi':
        return 1
    elif prioritas == 'Sedang':
        return 2
    else:
        return 3

def urutan_deadline(data):
    '''Urutkan berdasarkan prioritas, lalu deadline.'''
    data.sort(key=lambda t: datetime.strptime(t[2], "%d-%m-%Y"))

def urutan_prioritas(data):
    '''Urutkan berdasarkan prioritas, lalu deadline terdekat.'''
    urutan_deadline(data)
    data.sort(key=lambda t: nilai_prioritas(t[3]))

def kelompokkan_pengingat(data):
    '''Kelompokkan tugas BELUM selesai: terlambat, hari ini, mendekat(1-3 hari)'''
    terlambat = []
    hari_ini = []
    mendekat = []
    for t in data:
        if t[4] == 'Selesai':
            continue
        sisa = hitung_deadline(t[2])
        if sisa < 0:
            terlambat.append(t)
        elif sisa == 0:
            hari_ini.append(t)
        elif sisa <= 3:
            mendekat.append(t)
    return terlambat, hari_ini, mendekat

def hitung_statistik(data):
    '''Kembalikan jumlah selesai, belum, terlambat, dan skor konsistensi.'''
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

def hitung_kategori(data):
    '''Kembalikan list [kategori, total, selesai] untuk tiap kategori.'''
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