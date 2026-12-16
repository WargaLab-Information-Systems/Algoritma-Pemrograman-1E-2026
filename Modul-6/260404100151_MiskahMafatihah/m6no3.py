# Tugas Praktikum Soal No 3
inventaris = []

jumlah = int(input("Masukkan jumlah PC: "))

for i in range(jumlah):
    print("\nData PC ke-", i + 1)

    nama = input("Masukkan nama PC: ")
    status = input("Masukkan status PC (Normal/Rusak): ")
    ram = input("Masukkan kapasitas RAM (GB): ")

    inventaris.append([nama, status, ram])

def evaluasi_pc(status, ram):
    if status.lower() == "normal" and float(ram) >= 8:
        return "Layak"
    else:
        return "Tidak Layak"

print("\n=== HASIL EVALUASI INVENTARIS ===")

for pc in inventaris:
    nama = pc[0]
    status = pc[1]
    ram = pc[2]

    try:
        hasil = evaluasi_pc(status, ram)
    except (ValueError, TypeError):
        hasil = "Format RAM Kacau"

    print('{"PC: "' + nama + '", "Status": "' + hasil + '"}')


#try digunakan untuk mencoba menjalankan fungsi evaluasi.
# except digunakan untuk menangkap error jika terjadi kesalahan.
# ValueError muncul jika teks tidak bisa diubah menjadi angka.
# TypeError menangkap kesalahan tipe data tertentu.