# Tugas Praktikum Soal No 1
tugas = {}

while True:
    print("\n===== MENU TO-DO LIST =====")
    print("1. Tambah Tugas")
    print("2. Tampilkan Semua Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Jumlah Tugas Selesai dan Belum")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6):")

    if pilihan == "1":
        nama = input("Masukkan nama tugas:")

        if nama in tugas:
            print("Tugas sudah tersedia")
        else:
            tugas[nama] = "Belum Selesai"
            print("Tugas Berhasil ditambahkan")

    elif pilihan == "2":
        if not tugas:
            print("Belum ada tugas")
        else:
            print("\nDaftar Tugas:")
            for nama, status in tugas.items():
                print(nama, ":", status)

    elif pilihan == "3":
        nama = input("Masukkan nama tugas:")

        if nama in tugas:
            tugas[nama] = "Selesai"
            print("Tugas berhasil diselesaikan!")
        else:
            print("Tugas tidak ditemukan")

    elif pilihan == "4":
        nama = input("Masukkan nama tugas:")

        if nama in tugas:
            del tugas[nama]
            print("Tugas berhasil dihapus")
        else:
            print("Tugas tidak ditemukan")

    elif pilihan == "5":
        selesai = list(tugas.values()).count("Selesai") 
        belum = list(tugas.values()).count("Belum Selesai")

        print("Jumlah tugas selesai:", selesai)
        print("Jumlah tugas belum selesai:", belum)

    elif pilihan == "6":
        print("Program Selesai.")
        break

    else:
        print("Pilihan tidak valid!")

# tugas.values() = mengambil semua status tugas.
# list() = mengubah kumpulan status menjadi List.
# .count("Selesai") = menghitung berapa banyak status Selesai.