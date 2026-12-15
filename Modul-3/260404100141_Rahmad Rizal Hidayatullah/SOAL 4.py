jumlah_penuh = 0

for i in range(1, 11):
    print("--- Mahasiswa ke-%d ---" % i)
    nama = input("Nama                  : ")
    ipk = float(input("IPK                   : "))
    penghasilan = int(input("Penghasilan ortu/bulan: "))

    if ipk < 3.00:
        print(">> %s: IPK < 3.00, dilewati" % nama)
        continue


    if penghasilan <= 3000000:
        print(">> %s: BEASISWA PENUH" % nama)
        jumlah_penuh += 1
    elif penghasilan <= 5000000:
        print(">> %s: BEASISWA SEBAGIAN" % nama)
    else:
        print(">> %s: TIDAK dapat beasiswa" % nama)

    if jumlah_penuh == 3:
        print("Kuota penuh (3), seleksi dihentikan!")
        break

print("Total beasiswa penuh:", jumlah_penuh)
