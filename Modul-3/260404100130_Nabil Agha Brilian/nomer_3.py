jumlah_A = 0
jumlah_B = 0
jumlah_C = 0
jumlah_D = 0
jumlah_E = 0

total_nilai = 0

for i in range(1, 11):
    print("\nMahasiswa ke-", i)

    nama = input("Masukkan nama: ")
    tugas = float(input("Nilai tugas: "))
    uts = float(input("Nilai UTS: "))
    uas = float(input("Nilai UAS: "))

    nilai_akhir = tugas * 0.3 + uts * 0.3 + uas * 0.4

    if nilai_akhir >= 85:
        kategori = "A"
        jumlah_A = jumlah_A + 1
    elif nilai_akhir >= 75:
        kategori = "B"
        jumlah_B = jumlah_B + 1
    elif nilai_akhir >= 65:
        kategori = "C"
        jumlah_C = jumlah_C + 1
    elif nilai_akhir >= 50:
        kategori = "D"
        jumlah_D = jumlah_D + 1
    else:
        kategori = "E"
        jumlah_E = jumlah_E + 1

    print("Nama:", nama)
    print("Nilai akhir:", round(nilai_akhir, 2))
    print("Kategori:", kategori)

    total_nilai = total_nilai + nilai_akhir

    if i == 1:
        nilai_tertinggi = nilai_akhir
        nama_tertinggi = nama
        nilai_terendah = nilai_akhir
        nama_terendah = nama
    else:
        if nilai_akhir > nilai_tertinggi:
            nilai_tertinggi = nilai_akhir
            nama_tertinggi = nama

        if nilai_akhir < nilai_terendah:
            nilai_terendah = nilai_akhir
            nama_terendah = nama

print("\n=== REKAP NILAI KELAS ===")
print("Jumlah kategori A:", jumlah_A)
print("Jumlah kategori B:", jumlah_B)
print("Jumlah kategori C:", jumlah_C)
print("Jumlah kategori D:", jumlah_D)
print("Jumlah kategori E:", jumlah_E)

print("Nilai tertinggi:", nilai_tertinggi, "-", nama_tertinggi)
print("Nilai terendah:", nilai_terendah, "-", nama_terendah)
print("Rata-rata kelas:", round(total_nilai / 10, 2))
