n = int(input("Masukkan tinggi (2-15): "))
while n < 2 or n > 15:
    print("Tidak valid!")
    n = int(input("Masukkan tinggi (2-15): "))

for i in range(1, n + 1):
    for s in range(n - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print(j % 10, end="")
    for j in range(i - 1, 0, -1):
        print(j % 10, end="")
    print()

for i in range(n - 1, 0, -1):
    for s in range(n - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print(j % 10, end="")
    for j in range(i - 1, 0, -1):
        print(j % 10, end="")
    print()