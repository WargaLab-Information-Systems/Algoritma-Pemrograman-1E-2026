print("Masukkan kode rahasia 3 digit: ", end='', flush=True)
kode = int(input())
digit1 = int(float(kode) / 100)
digit2 = int(float(kode) / 10) % 10
digit3 = kode % 10
print("Digit pertama: " + str(digit1))
print("Digit kedua: " + str(digit2))
print("Digit ketiga: " + str(digit3))
pelacak = digit1 * digit3
print("Nilai pelacak awal: " + str(pelacak))
if digit2 % 2 != 0:
    pelacak = pelacak + 25
else:
    pelacak = pelacak - digit2
print("Nilai pelacak setelah tahap 1: " + str(pelacak))
if pelacak % 3 == 0:
    pelacak = int(float(pelacak) / 3)
else:
    pelacak = pelacak * 2
print("Nilai akhir (setelah tahap 2): " + str(pelacak))
if pelacak > 50:
    print("Status: Password terdeteksi Kategori A")
else:
    if pelacak > 20:
        print("Status: Password terdeteksi Kategori B")
    else:
        print("Status: Password Ditolak")
if pelacak % 2 == 0:
    print("Siklus Genap")
else:
    print("Siklus Ganjil")
