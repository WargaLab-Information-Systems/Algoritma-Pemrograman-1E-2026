todo = {}

while True:
    print("\n=== MENU TO-DO LIST ===")
    print("1. Tambah Tugas")
    print("2. Tampilkan Semua Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Hitung Status Tugas")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        nama_tugas = input("Masukkan nama tugas: ")

        if nama_tugas in todo:
            print("Tugas sudah ada!")
        else:
            todo[nama_tugas] = "Belum Selesai"
            print("Tugas berhasil ditambahkan!")

    elif pilihan == "2":
        if len(todo) == 0:
            print("Belum ada tugas.")
        else:
            print("\nDaftar Tugas:")
            for tugas, status in todo.items():
                print(tugas, ":", status)

    elif pilihan == "3":
        nama_tugas = input("Masukkan nama tugas: ")

        if nama_tugas in todo:
            todo[nama_tugas] = "Selesai"
            print("Tugas berhasil ditandai selesai!")
        else:
            print("Tugas tidak ditemukan!")

    elif pilihan == "4":
        nama_tugas = input("Masukkan nama tugas: ")

        if nama_tugas in todo:
            del todo[nama_tugas]
            print("Tugas berhasil dihapus!")
        else:
            print("Tugas tidak ditemukan!")

    elif pilihan == "5":
        selesai = 0
        belum_selesai = 0

        for status in todo.values():
            if status == "Selesai":
                selesai += 1
            else:
                belum_selesai += 1

        print("Jumlah tugas selesai:", selesai)
        print("Jumlah tugas belum selesai:", belum_selesai)

    elif pilihan == "6":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")