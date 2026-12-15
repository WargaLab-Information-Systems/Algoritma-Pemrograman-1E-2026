def fibonacci(n):  # membuat fungsi agar menghasilkan deret fibonacci
    a = 1
    b = 1

    for i in range(1, n + 1):  # mengulang proses dari hari pertama sampai hari yang dimasukkan.
        print("Hari ke-", i, ":", a, "pelanggan")

        a, b = b, a + b  # menggeser angka sebelumnya dan menjumlahkan agar mendapat angka fibonacci berikutnya

jumlah_hari = int(input("Masukkan jumlah hari: "))

if jumlah_hari > 0:
    print("\nPola Deret Fibonacci:")
    fibonacci(jumlah_hari)
else:
    print("Masukkan bilangan positif!")