nama_file = "tugas.txt"

def siapkan_file():
    with open(nama_file, "a") as f:
        pass

def baca_tugas():
    siapkan_file()
    with open(nama_file, "r") as f:
        isi = f.read().splitlines()

    data = []
    for baris in isi:
        if baris.strip() == "":
            continue
        bagian = baris.split("|")
        if len(bagian) == 5:
            data.append(bagian)
    return data

def simpan_tugas(data):
    with open(nama_file, "w") as f:
        for t in data:
            f.write("|".join(t) + "\n")
   