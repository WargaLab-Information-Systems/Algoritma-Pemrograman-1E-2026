total_gaji = 0

for hari in range(1, 8):
    print(f"\nHari ke-{hari}")

    lembur = int(input("Masukkan jam lembur (0, 1-3, 4, 6, atau 8): "))

    while lembur not in [0, 1, 2, 3, 4, 6, 8]:
        print("Jam lembur tidak sesuai ketentuan!")
        lembur = int(input("Masukkan ulang jam lembur: "))

    shift = input("Bekerja shift malam? (ya/tidak): ").lower()

    gaji_pokok = 100000
    upah_lembur = 0
    tambahan_malam = 0

    if 1 <= lembur <= 3:
        upah_lembur = lembur * 25000
    elif lembur == 4:
        upah_lembur = 100000
    elif lembur == 6:
        upah_lembur = 200000
    elif lembur == 8:
        upah_lembur = 300000
    elif lembur > 8:
        print("Jumlah lembur melebihi batas yang ditentukan.")
        upah_lembur = 0

    if shift == "ya":
        tambahan_malam = 50000

    gaji_harian = gaji_pokok + upah_lembur + tambahan_malam
    total_gaji += gaji_harian

    print(f"Gaji hari ke-{hari}: Rp{gaji_harian:,}".replace(",", "."))

print("\nTotal gaji mingguan: Rp"
      + format(total_gaji, ",").replace(",", "."))
