jumlah_penumpang = 0
total_pendapatan = 0
jarak_terjauh = 0
total_jarak = 0


while True:
    jarak = int(input("Jarak penumpang (km, 0 = selesai): "))


    if jarak == 0:
        break

    if jarak < 0:
        print("Jarak negatif tidak valid, ulangi!")
        continue

    jumlah_penumpang += 1


    if jarak <= 5:

        tarif = 3000
    elif jarak <= 15:

        tarif = 3000 + (jarak - 5) * 1000
    else:

        tarif = 13000 + (jarak - 15) * 500


    if jumlah_penumpang % 5 == 0:
        tarif = tarif // 2  # Diskon 50% (dibagi 2 buang koma)
        print("Penumpang ke-%d diskon 50%%" % jumlah_penumpang)


    print("Tarif penumpang ke-%d: Rp%d" % (jumlah_penumpang, tarif))

    total_pendapatan += tarif
    total_jarak += jarak

    if jarak > jarak_terjauh:
        jarak_terjauh = jarak

print("=== REKAP ===")
print("Jumlah penumpang :", jumlah_penumpang)
print("Total pendapatan : Rp%d" % total_pendapatan)
print("Jarak terjauh    :", jarak_terjauh, "km")


if jumlah_penumpang > 0:
    print("Rata-rata jarak  : %.2f km" % (total_jarak / jumlah_penumpang))
else:
    print("Rata-rata jarak  : 0 km")
