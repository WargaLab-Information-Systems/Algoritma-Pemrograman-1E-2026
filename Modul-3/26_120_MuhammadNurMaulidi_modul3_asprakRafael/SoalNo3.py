A = 0
B = 0
C = 0
D = 0
E = 0
total = 0

for i in range(10):
    print("Mahasiswa ke", i+1)
    n = input("Nama: ")
    t = int(input("Nilai tugas: "))
    u = int(input("Nilai UTS: "))
    s = int(input("Nilai UAS: "))
    hasil = t*0.3 + u*0.3 + s*0.4

    if hasil >= 85:
        h = "A"
        A += 1
    elif hasil >= 75:
        h = "B"
        B += 1
    elif hasil >= 65:
        h = "C"
        C += 1
    elif hasil >= 50:
        h = "D"
        D += 1
    else:
        h = "E"
        E += 1

    print("Hasil:",n, h)

    total += hasil

    if i == 0:
        tertinggi = hasil
        terendah = hasil
        namatinggi = n
        namarendah = n
    if hasil > tertinggi:
        tertinggi = hasil
        namatinggi = n
    if hasil < terendah:
        terendah = hasil
        namarendah = n

print("Jumlah A =", A)
print("Jumlah B =", B)
print("Jumlah C =", C)
print("Jumlah D =", D)
print("Jumlah E =", E)
print("Nilai tertinggi =", tertinggi, "oleh", namatinggi)
print("Nilai terendah =", terendah, "oleh", namarendah)
print("Rata-rata =", total/10)
