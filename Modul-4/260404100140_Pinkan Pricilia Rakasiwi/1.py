while True:
    baris = int(input("Masukkan jumlah baris lampu: "))
    if baris > 0:
        break
    print("Tidak boleh memasukkan angka negatif")

while True:
    jumlah_lampu = int(input("Masukkan jumlah lampu setiap baris: "))
    if jumlah_lampu > 0:
        break
    print("Tidak boleh memasukkan angka negatif")

for i in range(1, baris + 1):
    print(f"\nPemeriksaan baris ke-{i}")

    for j in range(1, jumlah_lampu + 1):
        if j % 3 == 0:
            print(f"Lampu {j}: mengalami gangguan")
        else:
            print(f"Lampu {j}: berfungsi normal")

print("\nPeriksa sumber listrik utama taman.")