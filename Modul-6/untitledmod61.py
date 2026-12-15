daftar = []
while True:
    nama = input("Masukkan nama calon anggota dan ketik *selesai* untuk berhenti : ")
    if nama == "selesai":
        break
    daftar.append(nama)

print("\nHasil Pemeriksaan")
for nama in daftar:
    if nama == "admin" or len(nama) < 4:
        print(f"Nama '{nama}' tidak valid")
    else:
        print(f"Nama '{nama}' valid")

penyusup = input("Masukkan nama yang dicurigai sebagai penyusup : ")
if penyusup in daftar:
    daftar.remove(penyusup)
    print(f"Nama '{penyusup}' berhasil dihapus")
else:
    print(f"Nama '{penyusup}' tidak ditemukan di pendaftaran")

print(" Daftar Anggota Akhir ")
for nama in daftar:
    print("-", nama)