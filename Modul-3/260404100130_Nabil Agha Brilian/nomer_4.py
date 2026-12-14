jumlah_beasiswa_penuh = 0

for i in range(1, 11):
    print("\nMahasiswa ke-", i)

    nama = input("Masukkan nama: ")
    ipk = float(input("Masukkan IPK: "))
    penghasilan = int(input("Penghasilan orang tua per bulan: "))

    if ipk < 3.00:
        print(nama, "tidak memenuhi syarat karena IPK kurang dari 3.00")
        continue

    if penghasilan <= 3000000:
        print(nama, "mendapat beasiswa penuh")
        jumlah_beasiswa_penuh = jumlah_beasiswa_penuh + 1

        if jumlah_beasiswa_penuh == 3:
            print("Kuota beasiswa penuh sudah terpenuhi.")
            break

    elif penghasilan <= 5000000:
        print(nama, "mendapat beasiswa sebagian")

    else:
        print(nama, "tidak mendapat beasiswa")

print("\nJumlah penerima beasiswa penuh:", jumlah_beasiswa_penuh)
print("Proses seleksi selesai.")