n = int(input("Masukkan bilangan bulat positif: "))

if n <=0 :
    print("input harus berupa bilangan bulat positif!")

else:
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end="")
        for k in range(2 * (n - i) + 3):
            print(" ", end="")
        for j in range(i, 0, -1):
            print(j, end="")

        print()
