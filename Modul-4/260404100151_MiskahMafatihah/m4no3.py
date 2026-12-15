while True:
    n = int(input("Masukan bilangan bulat positif: "))
    
    if n > 0:
        break
    else:
        print("Input harus lebih besar dari 0!")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")

    for spasi in range(2 * (n - i) + 3):
        print(" ", end=" ")

    for j in range(i, 0, -1):
        print(j, end=" ")

    print()