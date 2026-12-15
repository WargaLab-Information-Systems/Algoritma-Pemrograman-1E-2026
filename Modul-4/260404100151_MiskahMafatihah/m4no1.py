# Tugas Praktikum Soal No 1

while True:
    baris = int(input("Masukan jumlah baris lampu: "))
    if baris > 0:
        break
    print("angka inputan tidak boleh negatif!")
    print("Ulangi inputan!")
while True:
    jumlah_lampu = int(input("Masukan jumlah lampu setiap baris: "))
    if jumlah_lampu > 0:
        break
    print("angka inputan tidak boleh negatif!")
    print("Ulangi inputan!")
for i in range(1, baris + 1):
    print(f"\nPemeriksaan baris ke-{i}")

    for j in range(1, jumlah_lampu + 1):
        if j % 3 == 0:
            print(f"Lampu nomor {j}: Mengalami gangguan")
        else:
            print(f"Lampu nomor {j}: Berfungsi normal")

print("\nPeriksa sumber listrik utama taman!")
