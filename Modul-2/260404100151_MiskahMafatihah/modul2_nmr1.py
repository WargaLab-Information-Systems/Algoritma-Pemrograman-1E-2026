angka = int(input("Masukkan kode 3 digit: "))

digit1 = angka // 100
digit2 = (angka // 10) % 10
digit3 = angka % 10

pelacakAwal = digit1 * digit3

print("Digit 1:", digit1)
print("Digit 2:", digit2)
print("Digit 3:", digit3)

print("Nilai pelacak awal:", pelacakAwal)

if digit2 % 2 == 1:
    pelacakTahap1 = pelacakAwal + 25
else:
    pelacakTahap1 = pelacakAwal - digit2

print("Nilai pelacak setelah tahap 1:", pelacakTahap1)

if pelacakTahap1 % 3 == 0:
    nilaiAkhir = pelacakTahap1 // 3
else:
    nilaiAkhir = pelacakTahap1 * 2

print("Nilai pelacak setelah tahap 2:", nilaiAkhir)

if nilaiAkhir > 50:
    status = "Kategori A"
elif nilaiAkhir > 20:
    status = "Kategori B"
else:
    status = "Password Ditolak"

print("Status Password:", status)

if nilaiAkhir % 2 == 0:
    siklus = "Siklus Genap"
else:
    siklus = "Siklus Ganjil"

print("Siklus:", siklus)