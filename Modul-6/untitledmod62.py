
list_asisten = []
while True:
    nama = input("Masukkan nama asisten awal ketik *cukup* untuk berhenti) : ")
    if nama == "cukup":
        break
    list_asisten.append(nama)
asisten_awal = tuple(list_asisten)

tambahan = input("Masukkan nama asisten tambahan: ")
asisten_akhir = asisten_awal + (tambahan,)

list_hari = []
while True:
    hari = input("Masukkan nama hari tugas ketik *cukup* untuk berhenti) : ")
    if hari == "cukup":
        break
    list_hari.append(hari)
hari_tugas = tuple(list_hari)

asisten_kecuali = input("Masukkan nama asisten pengecualian : ")
hari_kecuali = input("Masukkan hari pengecualian: ")

print(" Jadwal Shift ")
jumlah = 0
for asisten in asisten_akhir:
    for hari in hari_tugas:
        if asisten == asisten_kecuali and hari == hari_kecuali:
            continue
        print(f"{asisten} - {hari}")
        jumlah += 1

print(f"Total shift yang berhasil dibuat: {jumlah}")