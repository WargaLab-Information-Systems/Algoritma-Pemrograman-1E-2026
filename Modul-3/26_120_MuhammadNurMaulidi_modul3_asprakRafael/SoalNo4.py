penuh = 0
sebagian = 0
tidak = 0

for i in range(10):
    print("Mahasiswa ke", i+1)
    nama = input("Nama: ")
    ipk = float(input("IPK: "))
    gaji = int(input("Penghasilan orang tua per bulan: "))

    if ipk < 3.00:
        print(nama, "- tidak memenuhi syarat (IPK kurang dari 3.00)")
        tidak += 1
        continue

    if gaji <= 3000000:
        print(nama, "- beasiswa PENUH")
        penuh += 1
    elif gaji <= 5000000:
        print(nama, "- beasiswa SEBAGIAN")
        sebagian += 1
    else:
        print(nama, "- tidak mendapat beasiswa")
        tidak += 1

    if penuh == 3:
        print("Kuota beasiswa penuh sudah terpenuhi, seleksi dihentikan.")
        break


print("Beasiswa penuh =", penuh)
print("Beasiswa sebagian =", sebagian)
print("Tidak dapat =", tidak)