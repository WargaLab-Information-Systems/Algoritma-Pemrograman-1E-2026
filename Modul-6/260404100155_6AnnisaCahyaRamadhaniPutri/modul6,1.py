calon_anggota = []
while True:
    nama = input("masukkan nama calon anggota (ketik 'selesai' untuk berhenti): ")
    if nama.lower() == "selesai":
        break
    calon_anggota.append(nama)

for nama in calon_anggota:
    if nama.lower() == "admin" or len(nama) < 4:
        print("nama TIDAK VALID",nama)
    else:
        print("nama VALID",nama)

penyusup = input("masukkan nama spesfik penyusup yang akan di hapus: ")
if penyusup in calon_anggota:
    calon_anggota.remove(penyusup)
    print(f"Berhasil! nama '{penyusup}' telah di hapus dari daftar")
else:
    print(
        f"aman! nma '{penyusup}' tidak ditemukan dalam pendaftaran (tidak ada"" yang dihapus)."
    )
print("daftar calon anggota akhir:", calon_anggota)