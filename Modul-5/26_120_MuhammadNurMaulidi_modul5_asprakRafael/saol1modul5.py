def jumlah_pelanggan(n):
    if n == 1 or n == 2:
        return 1
    else:
        return jumlah_pelanggan(n - 1) + jumlah_pelanggan(n - 2)

while True:
    try:
        n = int(input("Masukkan jumlah hari: "))
        if n > 0:
            break
        else:
            print("Harus lebih dari 0 ya, coba lagi!")
    except ValueError:
        print("Harus bilangan bulat, coba lagi!")

print("Jumlah pelanggan pada hari ke -", n, "adalah", jumlah_pelanggan(n), "orang")