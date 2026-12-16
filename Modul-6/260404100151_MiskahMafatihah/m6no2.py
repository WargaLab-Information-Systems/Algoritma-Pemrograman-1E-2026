# Tugas Praktikum Soal No 2
asisten_awal = []

while True:
    nama = input("Masukkan nama asisten (cukup untuk berhenti): ")

    if nama.lower() == "cukup":
        break

    asisten_awal.append(nama)

asisten_awal = tuple(asisten_awal)

tambahan = input("Masukkan nama asisten tambahan: ")

asisten_akhir = asisten_awal + (tambahan,)

hari_tugas = []

while True:
    hari = input("Masukkan hari tugas (cukup untuk berhenti): ")

    if hari.lower() == "cukup":
        break

    hari_tugas.append(hari)

hari_tugas = tuple(hari_tugas)

nama_izin = input("Masukkan nama asisten yang dikecualikan: ")
hari_izin = input("Masukkan hari yang dikecualikan: ")

print("\n=== Jadwal Shift Asisten ===")

for asisten in asisten_akhir:
    for hari in hari_tugas:

        if asisten == nama_izin and hari == hari_izin:
            continue

        print(asisten, "-", hari)