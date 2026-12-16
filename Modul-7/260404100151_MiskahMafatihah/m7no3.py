# Tugas Praktikum Soal No 3
undangan = set()
webinar_A = set()
webinar_B = set()

data = input("Masukkan nama undangan (pisahkan dengan koma): ")
undangan.update(nama.strip() for nama in data.split(","))

data = input("Masukkan peserta Webinar A (pisahkan dengan koma): ")
webinar_A.update(nama.strip() for nama in data.split(","))

data = input("Masukkan peserta Webinar B (pisahkan dengan koma): ")
webinar_B.update(nama.strip() for nama in data.split(","))

semua_peserta = webinar_A | webinar_B
print("\nSemua peserta: ", semua_peserta)

kedua_webinar = webinar_A & webinar_B
print("Peserta kedua webinar: ", kedua_webinar)

satu_webinar = webinar_A ^ webinar_B
print("Peserta hanya satu webinar: ", satu_webinar)

tidak_hadir = undangan - (webinar_A | webinar_B)
print("Undangan tidak hadir: ", tidak_hadir)

# split(",") memisahkan nama berdasarkan tanda koma.
# strip() menghilangkan spasi berlebihan di awal dan akhir nama.
# update() memasukkan semua nama tersebut ke dalam Set.