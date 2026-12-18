def jumlah_pelanggan(aku):
    if aku == 1 or aku == 2:
        return 1
    else:
        return jumlah_pelanggan(aku-1) + jumlah_pelanggan(aku-2)

n = int(input("Masukkan hari ke-n: "))
if n <= 0:
    print("masukkan hari dalam bentuk bilangan bulat positif")
else:
    hasil = jumlah_pelanggan(n)
    print("jumlah pelangan pada hari ke-", n, "adalah", hasil, "orang")