playlist = {}
def list_song():
    while True:
        print("\n=== Menu ===")
        print("1. Buat Playlist")
        print("2. Tambah Lagu")
        print("3. Tampilkan Semua Playlist")
        print("4. Cari Lagu")
        print("5. Hapus Lagu")
        print("6. Hapus Playlist")
        print("7. Keluar")
        try:
            opsi = int(input('Masukkan opsi: '))

            if opsi == 1:
                nama_playlist = input('Masukkan nama untuk Playlist: ')
                if nama_playlist not in playlist:
                    playlist[nama_playlist] = {}
                    print('Playlist sukses dibuat')
                else:
                    print('Playlist sudah ada')

            elif opsi == 2:
                if not playlist:
                    print('Belum ada playlist (╥﹏╥)')
                else :
                    nama_playlist = input("Masukkan playlist: ")
                    if nama_playlist in playlist:
                        judul_lagu = input('masukkan judul lagu: ')
                        penyanyi = input('masukkan nama penyanyi: ')

                        playlist[nama_playlist][judul_lagu] = penyanyi
                        print(f"Lagu {judul_lagu} berhasil ditambahkan ke playlist {nama_playlist}")
                    else:
                        print('Playlist tidak ditemukan ( ╹ -╹)?')
            
            elif opsi == 3:
                if not playlist:
                    print('Belum ada playlist (╥﹏╥)')
                else:
                    for nomor,(nama_playlist, lagu) in enumerate(playlist.items(), start=1):
                        print(f'{nomor}. {nama_playlist}')
                        for nomor,(judul_lagu, penyanyi) in enumerate(lagu.items(), start=1):
                            print(f'   {nomor}. {judul_lagu} - {penyanyi}')

            elif opsi == 4:
                judul_lagu = input('Masukkan judul lagu: ')
                found = False

                for nama_playlist, lagu in playlist.items():
                    if judul_lagu in lagu:
                        print(f'{nama_playlist} - {lagu[judul_lagu]}')
                        found = True
                if not found:
                    print('Lagu : 404 (╥﹏╥)!')
            
            elif opsi == 5:
                nama_playlist = input('Masukkan nama playlist: ')
                if nama_playlist in playlist:
                    judul_lagu = input('Masukkan judul: ')
                    if judul_lagu in playlist[nama_playlist]:
                        del playlist[nama_playlist][judul_lagu]
                        print('Lagu berhasil dihapus!')
                    else:
                        print('Lagu not found! (╥﹏╥)')
                else: 
                    print('Playlist not found! (╥﹏╥)')

            elif opsi == 6:
                nama_playlist = input('Masukkan nama playlist: ')
                if nama_playlist in playlist:
                    del playlist[nama_playlist]
                    print('Playlist berhasil dihapus!')
                else:
                    print('Playlist not found!')
            
            elif opsi == 7:
                print('! List closed successfully, have a good day (^_^) !')
                break
            else:
                print('!!! Not valid option, please choose valid option!!!')
        except ValueError:
            print('!!! Masukkan hanya angka !!!')
list_song()