
n = int(input("Masukkan bilangan bulat positif: "))

if n <= 0:
    print("Bilangan harus lebih dari 0.")
else:
    for i in range(1, n + 1):

        # Piramida pertama
        for j in range(1, i + 1):
            print(j, end="")

        # Jarak antara kedua piramida
        for spasi in range(2 * (n - i) + 1):
            print(" ", end="")

        # Piramida kedua sebagai cerminan
        for k in range(i, 0, -1):
            print(k, end="")

        print()
