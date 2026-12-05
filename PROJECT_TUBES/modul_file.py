NAMA_FILE = "tugas.txt"     # konstanta nama file penyimpanan
JUMLAH_BARIS = 5            # banyak baris untuk satu tugas


# membuat tugas.txt jika belum ada (mode "a" tidak menghapus isi file)
def siapkan_file():
    f = open(NAMA_FILE, "a")
    f.close()


# membaca semua tugas dari file -> list 2 dimensi
def baca_tugas():
    siapkan_file()
    f = open(NAMA_FILE, "r")
    isi = f.read().splitlines()      # satu baris file = satu isi list
    f.close()

    data = []
    for i in range(0, len(isi), JUMLAH_BARIS):
        if i + JUMLAH_BARIS <= len(isi):
            data.append(isi[i:i + JUMLAH_BARIS])    # irisan 5 baris = 1 tugas
    return data


# menulis ulang seluruh isi list ke file (mode "w")
def simpan_tugas(data):
    f = open(NAMA_FILE, "w")
    for t in data:
        for isian in t:
            f.write(isian + "\n")
    f.close()