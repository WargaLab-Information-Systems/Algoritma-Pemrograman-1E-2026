# Tugas Praktikum Soal No 2
total_gaji = 0

for hari in range(1, 8):
    print(f"\nHari ke-{hari}")
    gaji_pokok = 100000

    while True:
        lembur = int(input("Masukkan jam lembur (0-8): "))

        if lembur < 0:
            print("Jam lembur tidak boleh negatif!")
        elif lembur > 8:
            print("Lembur melebihi batas! Upah lembur tidak dihitung.")
            lembur = 0
            break
        elif lembur == 5 or lembur == 7:
            print("Jam lembur tidak sesuai ketentuan. Masukkan ulang!")
        else:
            break

    if 1 <= lembur <= 3:
        upah_lembur = lembur * 25000
    elif lembur == 4:
        upah_lembur = 100000
    elif lembur == 6:
        upah_lembur = 200000
    elif lembur == 8:
        upah_lembur = 300000
    else:
        upah_lembur = 0

    shift = input("Bekerja shift malam? (ya/tidak): ").strip().lower()

    if shift == "ya":
        tambahan_shift = 50000
    else:
        tambahan_shift = 0

    gaji_harian = gaji_pokok + upah_lembur + tambahan_shift

    total_gaji += gaji_harian

    print(f"Gaji hari ke-{hari}: Rp{gaji_harian:,.0f}")

print("\n==============================")
print(f"Total gaji mingguan: Rp{total_gaji:,.0f}")
print("==============================")
