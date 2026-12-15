asisten_awal = []
while True:
    nama = input("masukkan nama asisten (ketik 'cukup' untuk berhenti): ")
    if nama.lower() == "cukup":
        break
    asisten_awal.append(nama)

data_asisten_tetap = tuple(asisten_awal)
print(f"data asisten awal dikunci: {data_asisten_tetap}")
tambahan = input(
    "masukkan satu nama asisten tambah yang mendadak bergabung: "
)
semua_asisten = data_asisten_tetap + (tambahan,)
print(f"gabungan data asisten baru: {semua_asisten}")

hari_tugas = []
while True:
    hari = input("masukkan nama hari (ketik 'cukup' untuk berhenti): ")
    if hari.lower() == "cukup":
        break
    hari_tugas.append(hari)
data_hari = tuple(hari_tugas)
print(f"data hari dikunci: {data_hari}")

asisten_kecuali = input(
    "masukkan nama asisten yanng memiliki pengecualian (misal: ada kuliah): "
)
hari_kecuali = input(
    f"masukkan hari spesifik untuk '{asisten_kecuali}' yang harus dilewati: "
)
jadwal_berhasil = []
for asisten in semua_asisten:
    for hari in data_hari:
        if(
            asisten == asisten_kecuali and hari == hari_kecuali
        ):
            continue
        kombinasi = (asisten, hari)
        jadwal_berhasil.append(kombinasi)
        print(f"asisten: {asisten} hari: {hari}")
print(f"total kombinasi shift yang berhail dibuat: {len(jadwal_berhasil)}")