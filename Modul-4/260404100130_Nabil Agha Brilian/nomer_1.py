jumlah_baris = int(input("Masukkan jumlah baris lampu: "))

while jumlah_baris <= 0:
    print("Jumlah baris harus angka positif")
    jumlah_baris = int(input("Masukkan jumlah baris lampu: "))

jumlah_lampu = int(input("Masukkan jumlah lampu setiap baris: "))

while jumlah_lampu <= 0:
    print("Jumlah lampu harus angka positif")
    jumlah_lampu = int(input("Masukkan jumlah lampu setiap baris: "))

for baris in range(1, jumlah_baris + 1):
    print("\nPemeriksaan baris ke-", baris)

    for lampu in range(1, jumlah_lampu + 1):
        if lampu % 3 == 0:
            print("Lampu", lampu, "mengalami gangguan")
        else:
            print("Lampu", lampu, "berfungsi normal")

print("\nPeriksa sumber listrik utama taman!")