baris = int(input("Masukkan jumlah baris lampu: "))
lampu = int(input("Masukkan jumlah lampu setiap baris: "))

for b in range(1, baris + 1):
    print("Pemeriksaan baris ke-",b)

    for n in range(1, lampu + 1):
        if n % 3 == 0:
            print("Lampu ke-: Mengalami gangguan",n)
        else:
            print("Lampu ke-: Berfungsi normal",n)

print("Periksa sumber listrik utama taman!")
