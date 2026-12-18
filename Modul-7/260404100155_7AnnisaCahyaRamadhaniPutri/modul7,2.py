playlists = {}
    
while True:
        print("1. Buat Playlist Baru")
        print("2. Tambah Lagu ke Playlist")
        print("3. Tampilkan Semua Playlist & Isinya")
        print("4. Cari Lagu")
        print("5. Hapus Lagu dari Playlist")
        print("6. Hapus Playlist")
        print("7. Keluar")
        
        pilihan = input("Pilih menu (1-7): ")
        
        if pilihan == '1':
            nama_pl = input("Masukkan nama playlist baru: ").strip()
            if nama_pl:
                if nama_pl in playlists:
                    print("Playlist sudah ada.")
                else:
                    playlists[nama_pl] = {}
                print(f"Playlist '{nama_pl}' berhasil dibuat.")
            else:
                print("Nama playlist tidak boleh kosong.")
                
        elif pilihan == '2':
            if not playlists:
                print("Belum ada playlist yang dibuat.")
                continue
            nama_pl = input("Masukkan nama playlist: ").strip()
            if nama_pl in playlists:
                judul = input("Masukkan judul lagu: ").strip()
                penyanyi = input("Masukkan nama penyanyi: ").strip()
                if judul and penyanyi:
                    playlists[nama_pl][judul] = penyanyi
                    print(f"Lagu '{judul}' berhasil ditambahkan ke '{nama_pl}'.")
                else:
                    print("Judul dan penyanyi tidak boleh kosong.")
            else:
                print(f"Playlist '{nama_pl}' tidak ditemukan.")
                
        elif pilihan == '3':
            if not playlists:
                print("Belum ada playlist.")
            else:
                for pl, lagu_dict in playlists.items():
                    print(f"Playlist: {pl}")
                    if not lagu_dict:
                        print("  (Playlist masih kosong)")
                    else:
                        for judul, penyanyi in lagu_dict.items():
                            print(f"  - {judul} oleh {penyanyi}")
                            
        elif pilihan == '4':
            cari = input("Masukkan judul lagu yang ingin dicari: ").strip()
            ditemukan = False
            for pl, lagu_dict in playlists.items():
                if cari in lagu_dict:
                    print(f"Ditemukan! Lagu '{cari}' oleh {lagu_dict[cari]} ada di playlist '{pl}'.")
                    ditemukan = True
            if not ditemukan:
                print(f"Lagu '{cari}' tidak ditemukan di playlist manapun.")
                
        elif pilihan == '5':
            nama_pl = input("Masukkan nama playlist: ").strip()
            if nama_pl in playlists:
                judul = input("Masukkan judul lagu yang ingin dihapus: ").strip()
                if judul in playlists[nama_pl]:
                    del playlists[nama_pl][judul]
                    print(f"Lagu '{judul}' berhasil dihapus dari '{nama_pl}'.")
                else:
                    print(f"Lagu '{judul}' tidak ditemukan di playlist ini.")
            else:
                print(f"Playlist '{nama_pl}' tidak ditemukan.")
                
        elif pilihan == '6':
            nama_pl = input("Masukkan nama playlist yang ingin dihapus: ").strip()
            if nama_pl in playlists:
                del playlists[nama_pl]
                print(f"Playlist '{nama_pl}' berhasil dihapus.")
            else:
                print(f"Playlist '{nama_pl}' tidak ditemukan.")
                
        elif pilihan == '7':
            print("Keluar dari program Playlist Musik.")
            break
        else:
            print("Pilihan tidak valid. Silakan masukkan angka 1-7.")