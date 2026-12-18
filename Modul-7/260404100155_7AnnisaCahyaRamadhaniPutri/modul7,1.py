todo_list = {}
while True:
        print("1. tambah tugas")
        print("2. tampilkan semua tugas")
        print("3. tandai tugas selesai")
        print("4. hapus tugas")
        print("5. tampilkan jumlah tugas (selesai & belum)")
        print("6. keluar")
    
        pilihan = input("pilih menu (1-6): ")
    
        if pilihan == '1':
            tugas = input("masukkan nama tugas: ").strip()
            if tugas:
                if tugas in todo_list:
                    print("tugas sudah ada di dalam list")
                else:
                    todo_list[tugas] = "belum selesai"
                    print(f"tugas '{tugas}' berhasil di tambahkan")
            else:
                print("nama tugas tidak boleh kosong")
                
        elif pilihan == '2':
            if not todo_list:
                print("to-do list masih kosong")
            else:
                for tugas, status in todo_list.items():
                    print(f"{tugas} : [{status}]")

        elif pilihan == '3':
            tugas = input("masukkan tugas yang ingin di tandai: ").strip()
            if tugas in todo_list:
                todo_list[tugas] = "selesai"
                print(f"tugas '{tugas}' telah di tandai selesai")
            else:
                print(f"tugas '{tugas}' tidak ditemukan")

        elif pilihan == '4':
            tugas = input("masukkan nama tugas yang ingin dihapus: ").strip()
            try:
                tugas in todo_list
                del todo_list[tugas]
                print(f"tugas '{tugas}' berhasil di hapus")
            except ValueError:
                print(f"tugas '{tugas}' tidak ditemukan")
        elif pilihan == '5':
            selesai = sum(1 for status in todo_list.values() if status == "selesai")
            belum = len(todo_list) - selesai
            print(f"jumlah tugas selesai: {selesai}")
            print(f"jumlah tugas belum selesai: {belum}")
        elif pilihan == '6':
            print("keluar dari program to-do list")
            break
        else:
            print("pilihan tidak valid. silahkan masukkan angka 1-6")
