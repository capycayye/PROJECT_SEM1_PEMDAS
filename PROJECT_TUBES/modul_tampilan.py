import modul_hitung as mh

LEBAR = 60
LEBAR_TABEL = 75

def garis(karakter='=', lebar=LEBAR):
    print(karakter * lebar)

def tampilan_judul(teks):
    '''Cetak judul di tengah, diapit garis.'''
    garis('=')
    print(teks.center(LEBAR))
    garis('=')

def tampilan_dashboard(data):
    '''Dashboar pengingat: tugas terlambat hari ini, dan 1-3 hari lagi.'''
    terlambat, hari_ini_list, mendekat = mh.kelompokkan_pengingat(data)

    garis('=')
    print(f'CAPY SI PENGINGAT TUGAS KAMU - {mh.hari_ini()}')
    garis('=')

    if len(data) == 0:
        print("Belum ada tugas kamu nih. Tambah lewat menu 2")
    elif len(terlambat) + len(hari_ini_list) + len(mendekat) == 0:
        print('Aman, kamu belum ada tugas yang mendekati deadline.')
    else:
        if len(terlambat) > 0:
            print(f'[!] TUGAS KAMU SUDAH TERLAMBAT({len(terlambat)})')
            for t in terlambat:
                print(f'    -{t[0]}({mh.teks_sisa(mh.hitung_sisa_hari(t[2]))})')
    if len(hari_ini_list) > 0:
        print(f' [!] TUGAS KAMU HARUS SELESAI HARI INI ({len(hari_ini_list)})')
    for t in hari_ini_list:
        print(f'  -{t[0]}')
    if len(mendekat) > 0:
        print(f' [!] SELESAIKAN TUGAS KAMU DALAM 3 HARI ({len(mendekat)})')
        for t in mendekat:
            print(f'  -{t[0]}')
    garis("=")

def tampilan_tabel(data):
    '''Tampilkan daftar tugas dalam bentuk tabel.'''
    print(f'{'No':<4}{'Tugas':<22}{'Kategori':<12}{'Deadline':<12}{'Prioritas':<11}{'Status'}')
    garis('-', LEBAR_TABEL)
    for i in range(len(data)):
        t = data[i]
        if t[4] == 'Selesai':
            status = '✓'
        else:
            status = mh.tentukan_urgensi(mh.hitung_deadline(t[2]))
        print(f'{i+1:<4}{t[0][:20]:<22}{t[1]:<12}{t[2]:<12}{t[3]:<11}{status}')

def progress_bar(persen, panjang=20):
    '''Buat progress bar sederhana'''
    isi = int(persen / 100 * panjang)
    return '['+ '#' * isi + '-' * (panjang - isi) + f'] {persen:.0f}%'