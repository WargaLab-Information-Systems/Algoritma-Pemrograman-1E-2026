kuota_penuh = 0

for i in range(1, 3):
    print("\nMahasiswa ke-", i)

    nama = input("Masukkan nama: ")
    ipk = float(input("Masukkan IPK: "))

    if ipk < 3.00:
        print(nama, "tidak memenuhi syarat IPK")
        continue

    penghasilan = int(input("Penghasilan orang tua per bulan: "))

    if penghasilan <= 3000000:
        if kuota_penuh < 3:
            print(nama, "mendapat beasiswa penuh")
            kuota_penuh += 1

            if kuota_penuh == 3:
                print("Kuota beasiswa penuh sudah terpenuhi")
                break
        else:
            print(nama, "tidak mendapat beasiswa penuh")

    elif penghasilan <= 5000000:
        print(nama, "mendapat beasiswa sebagian")

    else:
        print(nama, "tidak mendapat beasiswa")