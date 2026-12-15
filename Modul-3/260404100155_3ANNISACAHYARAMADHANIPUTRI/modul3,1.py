kode = int(input())
digit1 = float(kode) / 100
digit2 = float(kode) / 10 % 10
digit3 = kode % 10
pelacak = digit1 * digit3
if digit2 % 2 == 0:
    pelacak = pelacak + 25
else:
    pelacak = pelacak - digit2
if pelacak % 3 == 0:
    nilaiakhir = float(pelacak) / 3
else:
    nilaiakhir = pelacak * 2
if nilaiakhir > 50:
    statuspassword = "kategori A"
else:
    if nilaiakhir > 20:
        statuspassword = "kategori B"
    else:
        statuspassword = "pasword ditolak"
if nilaiakhir % 2 == 0:
    statussiklus = "siklus genap"
else:
    statussiklus = "siklus ganjil"
print("digit pertama: " + str(digit1))
print("digit kedua:" + str(digit2))
print("digit ketiga: " + str(digit3))
print("nilai pelacak awal: " + str(digit1 * digit2))
print("nilaipelacak tahap 1: " + str(pelacak))
print("nilaipelacak akhir: " + str(nilaiakhir))
print("statuspassword: " + statuspassword)
print("status siklus: " + statussiklus)
