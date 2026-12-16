# Tugas Praktikum Soal No 1
anggota = []

while True:
    nama = input("Masukkan nama anggota (ketik selesai untuk berhenti): ")

    if nama.lower() == "selesai":
        break
    
    anggota.append(nama)

print("\n=== Pemeriksaan Nama Anggota ===")

for nama in anggota:
    if nama.lower() == "admin" or len(nama) < 4:
        print(nama, "Tidak Valid")
    else:
        print(nama, "Valid")

penyusup = input("\nMasukkan nama yang ingin dihapus: ")

if penyusup in anggota:
    anggota.remove(penyusup)
    print("Nama berhasil dihapus")
else:
    print("Nama tidak ditemukan, tidak ada yang dihapus")

print("\n=== Daftar Anggota Akhir ===")
print(anggota)