tugas = {}
def todolist():
    while True:
        print("\n=== List ===")
        print("1. Tambah Tugas")
        print("2. Tampilkan Semua Tugas")
        print("3. Tandai Tugas selesai")
        print("4. Hapus Tugas")
        print("5. Status Tugas")
        print("6. Keluar")
        try:
            opsi = int(input("Masukkan opsi: "))

            if opsi == 1:
                nama_tugas = input("Masukkan nama tugas: ")
                tugas[nama_tugas] = {'status': 'belum selesai'}
                print(f"Tugas {nama_tugas} berhasil ditambahkan")

            elif opsi == 2:
                if not tugas:
                    print("Tidak ada tugas ^_^")
                else:
                    for nomor,(nama_tugas, status) in enumerate(tugas.items(), start=1):
                        print(f"{nomor}. {nama_tugas} - {status['status']}")

            elif opsi == 3:
                if not tugas:
                    print("Aman, belum ada tugas ^_^")
                else:
                    while True:
                        nomor = int(input("Masukkan nomor tugas yang selesai: "))
                        if 1 <= nomor <= len(tugas):
                            nama_tugas = list(tugas.keys())[nomor - 1]
                            tugas[nama_tugas]['status'] = 'selesai'
                            print("Berhasil ditandai sebagai selesai")
                            break
                        else:
                            print("Tugas : 404!")
   
            elif opsi == 4:
                if not tugas:
                    print("Aman, belum ada tugas ^_^")
                else:
                    while True: 
                        nomor = int(input("Masukkan tugas yang ingin dihapus: "))
                        if  1 <= nomor <= len(tugas):
                            nama_tugas = list(tugas.keys())[nomor - 1]
                            del tugas[nama_tugas]
                            print("Tugas berhasil dihapus")
                            break
                        else:
                            print("tugas : 404!")

            elif opsi == 5:
                selesai = 0
                belum = 0
                for status in tugas.values():
                    if status['status'] == "selesai":
                        selesai += 1
                    else:
                        belum += 1
                print(f"Jumlah tugas selesai: {selesai}")
                print(f"Jumlah tugas belum selesai: {belum}")
                print(f"Total tugas: {len(tugas)}")

            elif opsi == 6:
                print("List closed successfully, have a good day ^_^")
                break

            else:
                print("!!!Not valid option! Please choose a valid option!!!")
        except ValueError:
            print("!!! Masukkan hanya angka !!!")
todolist()