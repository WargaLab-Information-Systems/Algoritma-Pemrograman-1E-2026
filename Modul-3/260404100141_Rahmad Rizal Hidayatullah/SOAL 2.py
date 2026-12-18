while True:
    tinggi = int(input("Tinggi setengah menara (2-15): "))
    if 2 <= tinggi <= 15:
        break
    print("Di luar rentang, ulangi!")

for baris in range(1, tinggi + 1):
    isi_baris = ""
    for angka in range(1, baris + 1):
        isi_baris = isi_baris + str(angka % 10)
    for angka in range(baris - 1, 0, -1):
        isi_baris = isi_baris + str(angka % 10)
    print(" " * (tinggi - baris) + isi_baris)


for baris in range(tinggi - 1, 0, -1):
    isi_baris = ""

    for angka in range(1, baris + 1):
        isi_baris = isi_baris + str(angka % 10)
    for angka in range(baris - 1, 0, -1):
        isi_baris = isi_baris + str(angka % 10)
    print(" " * (tinggi - baris) + isi_baris)
